"""CLI contract (main.py)."""
import main
from tests.conftest import make_sqlite


def test_cli_convert(tmp_path, capsys):
    make_sqlite(tmp_path / "kunden.db")
    assert main.main(["convert", str(tmp_path), "--types", "sqlite"]) == 0
    out = capsys.readouterr().out
    assert "kunden.db" in out and "1 geschrieben" in out
    assert (tmp_path / "kunden.db.txt").exists()


def test_cli_rejects_bad_type_and_dir(tmp_path, capsys):
    assert main.main(["convert", str(tmp_path), "--types", "excel"]) == 2
    assert main.main(["convert", str(tmp_path / "nope")]) == 2


def test_cli_quiet(tmp_path, capsys):
    make_sqlite(tmp_path / "kunden.db")
    main.main(["convert", str(tmp_path), "-q"])
    out = capsys.readouterr().out
    assert "kunden.db" not in out and "Fertig" in out
