"""Walk a folder, choose converters, apply exclusions, write TXT next to the source (arc42 5/6/8)."""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

import ocr
import output
import skiplist
from converters import Options, Skip, all_converters

# Folders written by exportPowerpointSlides / manageSparxRepos already carry text (arc42 8.3)
EXPORT_MARKERS = ("Alle_Folientexte.txt", "names.txt")

WRITTEN, SKIPPED, FAILED, NOTE = "geschrieben", "übersprungen", "Fehler", "Hinweis"


@dataclass
class Result:
    path: Path
    status: str
    detail: str = ""


@dataclass
class Stats:
    written: int = 0
    skipped: int = 0
    failed: int = 0
    results: list = field(default_factory=list)

    def add(self, r: Result):
        if r.status == NOTE:  # informational, not counted
            return
        self.results.append(r)
        if r.status == WRITTEN:
            self.written += 1
        elif r.status == SKIPPED:
            self.skipped += 1
        else:
            self.failed += 1


def _in_export_folder(path: Path, root: Path) -> bool:
    d = path.parent
    while True:
        if any((d / m).is_file() for m in EXPORT_MARKERS):
            return True
        if d == root or d.parent == d:
            return False
        d = d.parent


def plan(root: Path, opts: Options):
    """Yield (path, converter or None, skip_reason) for every candidate file under root."""
    convs = [c for c in all_converters() if c.name in opts.types]
    by_ext = {}
    for c in convs:
        for e in c.extensions:
            by_ext[e] = c
        if c.name == "sqlite" and opts.include_qea:
            for e in c.qea_extensions:
                by_ext[e] = c
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        for fn in sorted(filenames):
            p = Path(dirpath) / fn
            ext = p.suffix.lower()
            if ext in (".txt", ".tmp"):
                continue
            conv = by_ext.get(ext)
            if conv is None:
                continue
            if conv.name == "image" and _in_export_folder(p, root):
                yield p, None, "Export-Ordner mit vorhandener TXT"
                continue
            yield p, conv, ""


def run(root, opts: Options | None = None, force: bool = False, dry_run: bool = False,
        log: Callable[[Result], None] = lambda r: None,
        progress: Callable[[int, int], None] = lambda i, n: None,
        cancelled: Callable[[], bool] = lambda: False) -> Stats:
    root = Path(root).resolve()
    if not root.is_dir():
        raise NotADirectoryError(str(root))
    opts = opts or Options()
    stats = Stats()
    items = list(plan(root, opts))

    ocr_error = None
    if any(c is not None and c.needs_ocr for _, c, _ in items):
        try:
            ocr.check_tesseract()
        except ocr.OcrUnavailable as exc:
            ocr_error = str(exc)

    use_list = opts.use_skip_list and not dry_run
    lists: dict[Path, skiplist.SkipList] = {}

    def skip_list_for(folder: Path) -> skiplist.SkipList:
        if folder not in lists:
            sl = skiplist.SkipList(folder, opts.lang, opts.min_words)
            if sl.load_error:
                log(Result(sl.path, NOTE, sl.load_error))
            lists[folder] = sl
        return lists[folder]

    def flush(folder: Path):
        sl = lists.pop(folder, None)
        if sl is None:
            return
        try:
            sl.save()
        except OSError as exc:
            log(Result(sl.path, NOTE, f"Merkliste nicht gespeichert: {exc}"))

    try:
        for i, (path, conv, reason) in enumerate(items, start=1):
            if cancelled():
                break
            progress(i, len(items))
            for done in [f for f in lists if f != path.parent]:
                flush(done)  # os.walk order: a folder is finished once we leave it
            sl = skip_list_for(path.parent) if use_list and conv is not None and conv.needs_ocr else None
            r = _one(path, conv, reason, opts, force, dry_run, ocr_error, sl)
            stats.add(r)
            log(r)
    finally:
        for folder in list(lists):
            flush(folder)
    return stats


def _one(path, conv, reason, opts, force, dry_run, ocr_error, sl=None) -> Result:
    if conv is None:
        return Result(path, SKIPPED, reason)
    if not force and output.is_up_to_date(path):
        return Result(path, SKIPPED, "unverändert")
    if sl is not None and not force:
        remembered = sl.lookup(path)
        if remembered is not None:
            return Result(path, SKIPPED, f"gemerkt: {remembered}")
    if conv.needs_ocr and ocr_error:
        return Result(path, FAILED, ocr_error)
    if dry_run:
        return Result(path, WRITTEN, "(Probelauf, nichts geschrieben)")
    try:
        text = conv.convert(path, opts)
    except Skip as s:
        why = s.args[0] if s.args else ""
        if sl is not None:
            sl.record(path, why)  # ADR-006: only OCR skips are remembered, never errors
        return Result(path, SKIPPED, why)
    except Exception as exc:  # one bad file must not stop the run (arc42 6)
        return Result(path, FAILED, f"{type(exc).__name__}: {exc}")
    try:
        output.write_atomic(output.target_path(path), text)
    except OSError as exc:
        return Result(path, FAILED, f"Schreiben fehlgeschlagen: {exc}")
    if sl is not None:
        sl.forget(path)
    detail = ""
    if getattr(conv, "last_truncated", None):
        detail = f"gekürzt auf {opts.max_rows} Zeilen: " + ", ".join(conv.last_truncated)
    return Result(path, WRITTEN, detail)
