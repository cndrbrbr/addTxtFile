"""Per-folder list of OCR sources that yielded no usable text (ADR-006).

`.addtxtfile-skip.json` in each folder remembers images/scanned PDFs that produced no TXT, so
later runs do not OCR them again while mtime, size, language and min_words are unchanged.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

import output

FILENAME = ".addtxtfile-skip.json"
VERSION = 1
_FILE_ATTRIBUTE_HIDDEN = 0x2
_FILE_ATTRIBUTE_NORMAL = 0x80


def _set_windows_attr(path: Path, attr: int) -> None:
    if os.name != "nt":
        return
    try:
        import ctypes
        ctypes.windll.kernel32.SetFileAttributesW(str(path), attr)
    except Exception:  # cosmetic only
        pass


class SkipList:
    def __init__(self, folder: Path, lang: str, min_words: int):
        self.folder = Path(folder)
        self.path = self.folder / FILENAME
        self.lang, self.min_words = lang, min_words
        self.entries: dict[str, dict] = {}
        self.changed = False
        self.load_error: str | None = None
        self._load()

    def _load(self) -> None:
        if not self.path.is_file():
            return
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            files = data.get("files", {}) if data.get("version") == VERSION else {}
            self.entries = {k: v for k, v in files.items() if isinstance(v, dict)}
        except (OSError, ValueError, AttributeError) as exc:
            self.load_error = f"Merkliste unlesbar, wird ersetzt: {exc}"
            self.entries = {}
            self.changed = True

    @staticmethod
    def _sig(path: Path) -> tuple[float, int]:
        st = path.stat()
        return st.st_mtime, st.st_size

    def lookup(self, path: Path) -> str | None:
        """Reason if path is remembered and still valid, else None."""
        e = self.entries.get(path.name)
        if not e:
            return None
        try:
            mtime, size = self._sig(path)
        except OSError:
            return None
        if (e.get("mtime"), e.get("size"), e.get("lang"), e.get("min_words")) == (mtime, size, self.lang, self.min_words):
            return e.get("reason", "")
        return None

    def record(self, path: Path, reason: str) -> None:
        mtime, size = self._sig(path)
        entry = {"mtime": mtime, "size": size, "reason": reason, "lang": self.lang, "min_words": self.min_words}
        if self.entries.get(path.name) != entry:
            self.entries[path.name] = entry
            self.changed = True

    def forget(self, path: Path) -> None:
        if self.entries.pop(path.name, None) is not None:
            self.changed = True

    def save(self) -> None:
        """Write atomically if something changed; drop entries of vanished files; delete when empty.
        Raises OSError (e.g. read-only folder) — the caller logs it and carries on."""
        for name in [n for n in self.entries if not (self.folder / n).is_file()]:
            del self.entries[name]
            self.changed = True
        if not self.changed:
            return
        if not self.entries:
            if self.path.exists():
                self.path.unlink()
            self.changed = False
            return
        text = json.dumps({"version": VERSION, "files": dict(sorted(self.entries.items()))},
                          ensure_ascii=False, indent=1) + "\n"
        if self.path.exists():
            _set_windows_attr(self.path, _FILE_ATTRIBUTE_NORMAL)  # os.replace may refuse hidden targets
        output.write_atomic(self.path, text)
        _set_windows_attr(self.path, _FILE_ATTRIBUTE_HIDDEN)
        self.changed = False
