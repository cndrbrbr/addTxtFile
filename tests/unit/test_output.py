"""ADR-001, arc42 8.2: target naming, freshness, atomic write."""
import os
from pathlib import Path

import output


def test_target_keeps_source_extension(tmp_path):
    assert output.target_path(tmp_path / "foto.jpg") == tmp_path / "foto.jpg.txt"
    assert output.target_path(tmp_path / "bericht.pdf") != output.target_path(tmp_path / "bericht.jpg")


def test_up_to_date_by_mtime(tmp_path):
    src = tmp_path / "a.png"
    src.write_bytes(b"x")
    assert not output.is_up_to_date(src)
    tgt = output.target_path(src)
    tgt.write_text("t")
    os.utime(src, (1000, 1000))
    os.utime(tgt, (2000, 2000))
    assert output.is_up_to_date(src)
    os.utime(src, (3000, 3000))
    assert not output.is_up_to_date(src)


def test_write_atomic_utf8_no_tmp_left(tmp_path):
    p = tmp_path / "x.db.txt"
    output.write_atomic(p, "Größe ß\n")
    assert p.read_bytes() == "Größe ß\n".encode("utf-8")
    assert [f.name for f in tmp_path.iterdir()] == ["x.db.txt"]
