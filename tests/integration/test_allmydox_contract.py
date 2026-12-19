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
