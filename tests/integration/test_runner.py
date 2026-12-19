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
