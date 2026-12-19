"""ADR-004, arc42 8.1/8.3/8.4: SQLite text extraction."""
import sqlite3

import pytest

from converters import Options, Skip
from converters.sqlite_db import SqliteConverter
from tests.conftest import digest, make_allmydox_db, make_sqlite


def test_text_columns_only(tmp_path):
    db = make_sqlite(tmp_path / "kunden.db")
    text = SqliteConverter().convert(db, Options())
    assert "Tabelle kunden" in text
    assert "Müller GmbH | Hamburg" in text
    assert "Schmidt AG" in text
    assert "1200.5" not in text and "PNG" not in text
    assert "Tabelle leer" not in text


def test_read_only_source_unchanged(tmp_path):
    db = make_sqlite(tmp_path / "kunden.sqlite")
    before = digest(db)
    SqliteConverter().convert(db, Options())
    assert digest(db) == before
    assert not (tmp_path / "kunden.sqlite-wal").exists()


def test_max_rows_truncates_and_reports(tmp_path):
    db = make_sqlite(tmp_path / "gross.db", rows=[(f"Name{i}", "Ort", 0.0, None) for i in range(10)])
    conv = SqliteConverter()
    text = conv.convert(db, Options(max_rows=3))
    assert text.count("\n") - 1 == 3  # header + 3 rows
    assert conv.last_truncated == ["kunden"]


def test_allmydox_index_is_skipped(tmp_path):
    with pytest.raises(Skip, match="Index"):
        SqliteConverter().convert(make_allmydox_db(tmp_path / "allmydox.db"), Options())


def test_findethedox_cache_is_skipped(tmp_path):
    with pytest.raises(Skip, match="Index"):
        SqliteConverter().convert(make_sqlite(tmp_path / "allmydox.cache.db"), Options())


def test_non_sqlite_db_file_is_skipped(tmp_path):
    p = tmp_path / "thumbs.db"
    p.write_bytes(b"\xd0\xcf\x11\xe0 not sqlite")
    with pytest.raises(Skip, match="keine SQLite"):
        SqliteConverter().convert(p, Options())


def test_no_text_raises_skip(tmp_path):
    p = tmp_path / "zahlen.db"
    c = sqlite3.connect(p)
    c.execute("CREATE TABLE t (n INTEGER)")
    c.execute("INSERT INTO t VALUES (1)")
    c.commit(); c.close()
    with pytest.raises(Skip):
        SqliteConverter().convert(p, Options())


def test_odd_table_names_quoted(tmp_path):
    p = tmp_path / "odd.db"
    c = sqlite3.connect(p)
    c.execute('CREATE TABLE "my ""table""" (t TEXT)')
    c.execute('INSERT INTO "my ""table""" VALUES (\'Inhalt\')')
    c.commit(); c.close()
    assert "Inhalt" in SqliteConverter().convert(p, Options())
