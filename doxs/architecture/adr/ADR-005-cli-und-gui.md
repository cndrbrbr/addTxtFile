# ADR-005: CLI-Kern plus PyQt6-GUI

**Status:** Proposed

## Kontext
allmydox hat `main.py` (CLI) und `gui.py` (PyQt6), die anderen Exporter haben GUIs mit `start.bat`.

## Entscheidung
Logik in `runner.py`, darauf eine CLI (`main.py`) und eine schlanke PyQt6-GUI (`gui.py`: Ordner wählen, Typen ankreuzen, Sprache, Start, Log, Fortschritt). `start.*` startet die GUI.

## Alternativen
- Nur CLI – einfacher, aber uneinheitlich mit der Suite.
- Integration in allmydox als Vorverarbeitung – koppelt OCR-Abhängigkeit an den Indexer, widerspricht eigenständigem Repo.

## Konsequenzen
PyQt6 als Abhängigkeit (in der Suite bereits vorhanden). Tests decken `runner`/Konverter ab; GUI nur Smoke-Test.
