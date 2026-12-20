"""Contract: allmydox reads what addTxtFile writes (arc42 3). Runs if allmydox is checked out next to this repo."""
import importlib.util
import sys
from pathlib import Path

import pytest

import runner
from tests.conftest import make_sqlite

ALLMYDOX = Path(__file__).resolve().parents[3] / "allmydox"


@pytest.mark.skipif(not (ALLMYDOX / "extractor.py").is_file(), reason="allmydox nicht neben addTxtFile ausgecheckt")
def test_allmydox_extractor_reads_output(tmp_path):
    spec = importlib.util.spec_from_file_location("allmydox_extractor", ALLMYDOX / "extractor.py")
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except ImportError as exc:
        pytest.skip(f"allmydox-Abhängigkeit fehlt: {exc}")
    make_sqlite(tmp_path / "kunden.db")
    runner.run(tmp_path)
    pages = mod.extract(tmp_path / "kunden.db.txt")
    assert pages and pages[0][0] == 1 and "Müller GmbH" in pages[0][1]


def test_allmydox_default_extensions_ignore_skip_list():
    """allmydox scans only its default extensions; the skip list must not be one of them (ADR-006)."""
    import skiplist
    main_py = ALLMYDOX / "main.py"
    if not main_py.is_file():
        pytest.skip("allmydox nicht neben addTxtFile ausgecheckt")
    src = main_py.read_text(encoding="utf-8")
    assert '"txt"' in src  # sanity: we are looking at the default extension list
    assert Path(skiplist.FILENAME).suffix.lstrip(".") not in ("txt", "pdf", "doc", "docx", "xls", "xlsx", "html", "htm")
    assert '"json"' not in src
