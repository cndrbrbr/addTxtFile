"""ADR-006: per-folder skip list."""
import json
import os

import skiplist
from skiplist import FILENAME, SkipList


def _src(tmp_path, name="foto.jpg", data=b"bild"):
    p = tmp_path / name
    p.write_bytes(data)
    return p


def test_record_save_and_reload(tmp_path):
    p = _src(tmp_path)
    sl = SkipList(tmp_path, "deu+eng", 3)
    sl.record(p, "zu wenig Text")
    sl.save()
    data = json.loads((tmp_path / FILENAME).read_text(encoding="utf-8"))
    assert data["version"] == 1 and data["files"]["foto.jpg"]["reason"] == "zu wenig Text"
    assert SkipList(tmp_path, "deu+eng", 3).lookup(p) == "zu wenig Text"


def test_invalid_after_change_of_source_or_options(tmp_path):
    p = _src(tmp_path)
    sl = SkipList(tmp_path, "deu+eng", 3)
    sl.record(p, "x")
    sl.save()
    assert SkipList(tmp_path, "eng", 3).lookup(p) is None
    assert SkipList(tmp_path, "deu+eng", 2).lookup(p) is None
    p.write_bytes(b"anderes bild, andere groesse")
    assert SkipList(tmp_path, "deu+eng", 3).lookup(p) is None
    sl2 = SkipList(tmp_path, "deu+eng", 3)
    sl2.record(p, "x")
    st = p.stat()
    os.utime(p, (st.st_atime, st.st_mtime + 5))
    assert sl2.lookup(p) is None


def test_corrupt_file_ignored_and_replaced(tmp_path):
    p = _src(tmp_path)
    (tmp_path / FILENAME).write_text("{kaputt", encoding="utf-8")
    sl = SkipList(tmp_path, "deu+eng", 3)
    assert sl.load_error and sl.lookup(p) is None
    sl.record(p, "x")
    sl.save()
    assert json.loads((tmp_path / FILENAME).read_text(encoding="utf-8"))["files"]


def test_unknown_version_ignored(tmp_path):
    p = _src(tmp_path)
    (tmp_path / FILENAME).write_text(json.dumps({"version": 99, "files": {"foto.jpg": {}}}))
    assert SkipList(tmp_path, "deu+eng", 3).lookup(p) is None


def test_empty_list_deletes_file_and_orphans_pruned(tmp_path):
    a, b = _src(tmp_path, "a.png"), _src(tmp_path, "b.png")
    sl = SkipList(tmp_path, "deu+eng", 3)
    sl.record(a, "x")
    sl.record(b, "x")
    sl.save()
    b.unlink()
    sl = SkipList(tmp_path, "deu+eng", 3)
    sl.save()
    assert list(json.loads((tmp_path / FILENAME).read_text())["files"]) == ["a.png"]
    sl.forget(a)
    sl.save()
    assert not (tmp_path / FILENAME).exists()


def test_unchanged_list_is_not_rewritten(tmp_path):
    p = _src(tmp_path)
    sl = SkipList(tmp_path, "deu+eng", 3)
    sl.record(p, "x")
    sl.save()
    os.utime(tmp_path / FILENAME, (1000, 1000))
    sl = SkipList(tmp_path, "deu+eng", 3)
    sl.record(p, "x")
    sl.save()
    assert (tmp_path / FILENAME).stat().st_mtime == 1000


def test_hidden_attribute_only_on_windows(monkeypatch, tmp_path):
    calls = []
    monkeypatch.setattr(skiplist, "_set_windows_attr", lambda path, attr: calls.append(attr))
    p = _src(tmp_path)
    sl = SkipList(tmp_path, "deu+eng", 3)
    sl.record(p, "x")
    sl.save()
    assert calls[-1] == skiplist._FILE_ATTRIBUTE_HIDDEN
