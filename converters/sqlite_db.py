"""SQLite databases -> text of all TEXT values (ADR-004). Opened read-only."""
import sqlite3
from pathlib import Path

from . import Options, Skip

SQLITE_MAGIC = b"SQLite format 3\x00"


def is_sqlite(path: Path) -> bool:
    try:
        with open(path, "rb") as fh:
            return fh.read(16) == SQLITE_MAGIC
    except OSError:
        return False


def _quote(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def is_suite_index(tables: set[str], path: Path) -> bool:
    """allmydox.db (documents + nouns) or a findethedox cache (*.cache.db) — never index these."""
    if path.name.lower().endswith(".cache.db"):
        return True
    return {"documents", "nouns"} <= {t.lower() for t in tables}


class SqliteConverter:
    name = "sqlite"
    extensions = {".db", ".sqlite", ".sqlite3"}
    qea_extensions = {".qea", ".qeax"}
    needs_ocr = False

    def __init__(self):
        self.last_truncated: list[str] = []

    def convert(self, path: Path, opts: Options) -> str:
        if not is_sqlite(path):
            raise Skip("keine SQLite-Datei")
        uri = path.resolve().as_uri() + "?mode=ro"
        conn = sqlite3.connect(uri, uri=True)
        conn.text_factory = lambda b: b.decode("utf-8", errors="replace")
        self.last_truncated = []
        try:
            tables = [r[0] for r in conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
            if is_suite_index(set(tables), path):
                raise Skip("Index der Suite (allmydox/findethedox)")
            blocks = []
            for table in tables:
                lines = []
                cur = conn.execute(f"SELECT * FROM {_quote(table)} LIMIT ?", (opts.max_rows + 1,))
                for n, row in enumerate(cur):
                    if n >= opts.max_rows:
                        self.last_truncated.append(table)
                        break
                    values = [v.strip() for v in row if isinstance(v, str) and v.strip()]
                    if values:
                        lines.append(" | ".join(values))
                if lines:
                    blocks.append(f"Tabelle {table}\n" + "\n".join(lines))
        finally:
            conn.close()
        if not blocks:
            raise Skip("keine Textinhalte")
        return "\n\n".join(blocks) + "\n"
