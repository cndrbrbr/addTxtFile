"""End-to-end over a temp folder: arc42 Kap. 10, Q-1 … Q-7."""
import os
from pathlib import Path

import ocr
import runner
from converters import Options
from tests.conftest import (HAS_TESSERACT, digest, make_allmydox_db, make_image, make_scanned_pdf,
                            make_sqlite, make_text_pdf, needs_ocr)


def corpus(root: Path) -> Path:
    make_image(root / "foto.png", ["Besprechung Projektplan", "Termin Freitag"])
    sub = root / "scans"
    sub.mkdir()
    make_scanned_pdf(sub / "scan.pdf", [["Kündigung Mietvertrag", "Wohnung Berlin"]])
    make_text_pdf(root / "text.pdf", ["Dieses PDF hat eine Textebene und genug Zeichen."])
    make_sqlite(root / "kunden.db")
    make_allmydox_db(root / "allmydox.db")
    (root / "notiz.txt").write_text("schon Text")
    return root


def txts(root: Path):
    return sorted(str(p.relative_to(root)) for p in root.rglob("*.txt"))


@needs_ocr
def test_q1_q4_q6_first_run(tmp_path):
    root = corpus(tmp_path)
    sources = [p for p in root.rglob("*") if p.is_file()]
    before = {p: digest(p) for p in sources}
    stats = runner.run(root)
    assert txts(root) == ["foto.png.txt", "kunden.db.txt", "notiz.txt", "scans/scan.pdf.txt"]
    assert stats.written == 3 and stats.failed == 0
    assert "Projektplan" in (root / "foto.png.txt").read_text(encoding="utf-8")
    assert "Mietvertrag" in (root / "scans/scan.pdf.txt").read_text(encoding="utf-8")
    assert all(digest(p) == h for p, h in before.items())  # Q-6
    assert not (root / "allmydox.db.txt").exists()  # Q-4


@needs_ocr
def test_q2_q3_incremental(tmp_path):
    root = corpus(tmp_path)
    runner.run(root)
    assert runner.run(root).written == 0  # Q-2
    img = root / "foto.png"
    make_image(img, ["Neuer Inhalt Budget"])
    future = (root / "foto.png.txt").stat().st_mtime + 10
    os.utime(img, (future, future))
    s = runner.run(root)
    assert s.written == 1  # Q-3
    assert "Budget" in (root / "foto.png.txt").read_text(encoding="utf-8")
    assert runner.run(root, force=True).written == 3


def test_q5_broken_file_does_not_stop_run(tmp_path):
    (tmp_path / "kaputt.png").write_bytes(b"garbage")
    make_sqlite(tmp_path / "kunden.db")
    s = runner.run(tmp_path, Options(types={"image", "sqlite"}))
    assert s.failed == 1
    assert (tmp_path / "kunden.db.txt").exists()


def test_q7_no_tesseract_sqlite_still_runs(tmp_path, monkeypatch):
    monkeypatch.setattr(ocr, "_checked", {})
    monkeypatch.setattr(ocr, "find_tesseract", lambda: None)
    make_image(tmp_path / "foto.png", ["Text"])
    make_sqlite(tmp_path / "kunden.db")
    s = runner.run(tmp_path)
    assert (tmp_path / "kunden.db.txt").exists()
    failed = [r for r in s.results if r.status == runner.FAILED]
    assert len(failed) == 1 and "Tesseract" in failed[0].detail
    monkeypatch.setattr(ocr, "_checked", {})


def test_export_folders_images_skipped(tmp_path):
    exp = tmp_path / "20260504120030_Praesentation"
    exp.mkdir()
    (exp / "Alle_Folientexte.txt").write_text("Folien")
    make_image(exp / "001_Titel.png", ["Folie"])
    sparx = tmp_path / "Modell" / "pkg"
    sparx.mkdir(parents=True)
    (tmp_path / "Modell" / "names.txt").write_text("x")
    make_image(sparx / "diagramm.png", ["Diagramm"])
    s = runner.run(tmp_path)
    assert s.written == 0 and s.skipped == 2
    assert all("Export" in r.detail for r in s.results)


def test_qea_only_when_enabled(tmp_path):
    make_sqlite(tmp_path / "modell.qea")
    assert runner.run(tmp_path).written == 0
    assert runner.run(tmp_path, Options(include_qea=True)).written == 1


def test_types_filter_and_dry_run(tmp_path):
    make_sqlite(tmp_path / "kunden.db")
    make_image(tmp_path / "foto.png", ["Text"])
    s = runner.run(tmp_path, Options(types={"sqlite"}), dry_run=True)
    assert s.written == 1 and len(s.results) == 1
    assert txts(tmp_path) == []


def test_not_a_directory(tmp_path):
    import pytest
    with pytest.raises(NotADirectoryError):
        runner.run(tmp_path / "fehlt")


def test_unwritable_folder_reports_error(tmp_path):
    if os.name == "nt" or os.geteuid() == 0:
        import pytest
        pytest.skip("Schreibschutz per chmod nicht prüfbar (Windows/root)")
    make_sqlite(tmp_path / "kunden.db")
    tmp_path.chmod(0o555)
    try:
        s = runner.run(tmp_path)
    finally:
        tmp_path.chmod(0o755)
    assert s.failed == 1 and "Schreiben" in s.results[0].detail


# --- ADR-006: Merkliste (Q-9) -------------------------------------------------

import skiplist  # noqa: E402
from PIL import Image  # noqa: E402


def _count_ocr(monkeypatch, text="zu"):
    calls = []

    def fake(image, lang="deu+eng"):
        calls.append(lang)
        return text
    monkeypatch.setattr(ocr, "ocr_image", fake)
    monkeypatch.setattr(ocr, "check_tesseract", lambda: "fake")
    return calls


def _blank(path):
    Image.new("RGB", (400, 300), "white").save(path)
    return path


def test_q9_second_run_does_not_ocr_again(tmp_path, monkeypatch):
    calls = _count_ocr(monkeypatch)
    _blank(tmp_path / "a.png")
    sub = tmp_path / "sub"
    sub.mkdir()
    _blank(sub / "b.png")
    s1 = runner.run(tmp_path)
    assert len(calls) == 2 and s1.skipped == 2
    assert (tmp_path / skiplist.FILENAME).is_file() and (sub / skiplist.FILENAME).is_file()
    s2 = runner.run(tmp_path)
    assert len(calls) == 2
    assert all(r.detail.startswith("gemerkt:") for r in s2.results)
    assert not list(tmp_path.rglob("*.json.txt"))  # the list itself is never a source


def test_q9_changed_image_is_checked_again(tmp_path, monkeypatch):
    calls = _count_ocr(monkeypatch)
    a = _blank(tmp_path / "a.png")
    _blank(tmp_path / "b.png")
    runner.run(tmp_path)
    Image.new("RGB", (500, 300), "white").save(a)
    runner.run(tmp_path)
    assert len(calls) == 3


def test_force_and_no_skip_list_bypass(tmp_path, monkeypatch):
    calls = _count_ocr(monkeypatch)
    _blank(tmp_path / "a.png")
    runner.run(tmp_path)
    runner.run(tmp_path, force=True)
    runner.run(tmp_path, Options(use_skip_list=False))
    assert len(calls) == 3


def test_image_that_later_yields_text_leaves_list(tmp_path, monkeypatch):
    calls = _count_ocr(monkeypatch)
    a = _blank(tmp_path / "a.png")
    runner.run(tmp_path)
    monkeypatch.setattr(ocr, "ocr_image", lambda image, lang="": "jetzt genug Text hier")
    runner.run(tmp_path, force=True)
    assert (tmp_path / "a.png.txt").exists()
    assert not (tmp_path / skiplist.FILENAME).exists()


def test_errors_and_dry_run_are_not_remembered(tmp_path, monkeypatch):
    _count_ocr(monkeypatch)
    (tmp_path / "kaputt.png").write_bytes(b"garbage")
    _blank(tmp_path / "a.png")
    runner.run(tmp_path, dry_run=True)
    assert not (tmp_path / skiplist.FILENAME).exists()
    runner.run(tmp_path)
    files = __import__("json").loads((tmp_path / skiplist.FILENAME).read_text())["files"]
    assert list(files) == ["a.png"]


def test_remembered_files_skip_even_without_tesseract(tmp_path, monkeypatch):
    _count_ocr(monkeypatch)
    _blank(tmp_path / "a.png")
    runner.run(tmp_path)
    monkeypatch.setattr(ocr, "check_tesseract", lambda: (_ for _ in ()).throw(ocr.OcrUnavailable("weg")))
    s = runner.run(tmp_path)
    assert s.failed == 0 and s.results[0].detail.startswith("gemerkt:")


def test_readonly_folder_does_not_abort(tmp_path, monkeypatch):
    if os.name == "nt" or os.geteuid() == 0:
        import pytest
        pytest.skip("Schreibschutz per chmod nicht prüfbar (Windows/root)")
    _count_ocr(monkeypatch)
    _blank(tmp_path / "a.png")
    notes = []
    tmp_path.chmod(0o555)
    try:
        s = runner.run(tmp_path, log=notes.append)
    finally:
        tmp_path.chmod(0o755)
    assert s.failed == 0 and s.skipped == 1
    assert any(r.status == runner.NOTE and "nicht gespeichert" in r.detail for r in notes)


def test_corrupt_list_is_reported_and_replaced(tmp_path, monkeypatch):
    _count_ocr(monkeypatch)
    _blank(tmp_path / "a.png")
    (tmp_path / skiplist.FILENAME).write_text("{kaputt")
    notes = []
    s = runner.run(tmp_path, log=notes.append)
    assert any(r.status == runner.NOTE and "unlesbar" in r.detail for r in notes)
    assert len(s.results) == 1  # notes are not counted
    assert "a.png" in (tmp_path / skiplist.FILENAME).read_text()
