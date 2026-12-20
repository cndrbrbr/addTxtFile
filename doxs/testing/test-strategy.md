# Teststrategie (Stand v0.2.0)

Framework: **pytest** (neu, da in der Suite noch kein Testframework existiert). Testdaten werden in den Tests erzeugt (`tests/conftest.py`: Pillow zeichnet Text in Bilder, PyMuPDF baut PDFs aus Bildern, `sqlite3` baut DBs) – keine produktiven Daten im Repo.

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m pytest -rs
```

| Datei | Art | Prüft |
|---|---|---|
| `tests/unit/test_output.py` | Unit | Zielpfad, Aktualität per mtime, atomares UTF-8-Schreiben |
| `tests/unit/test_sqlite.py` | Unit/Negativ | Textwerte, BLOB/Zahlen ignoriert, `max_rows`, read-only, allmydox.db/Cache ausgeschlossen, Nicht-SQLite-`.db`, Tabellennamen mit Sonderzeichen |
| `tests/unit/test_pdf_scan.py` | Unit/Negativ | Text-PDF übersprungen, Seiten-Erkennung, OCR mit `\f`, gemischte PDF nur Scan-Seiten, verschlüsselte PDF |
| `tests/unit/test_image.py` | Unit/Negativ | OCR inkl. Umlaute, JPEG, leeres Bild, Icon, defektes Bild |
| `tests/integration/test_runner.py` | Integration/E2E | Q-1 … Q-7, Exportordner, `.qea`, Typfilter, Probelauf, fehlender Ordner, fehlende Schreibrechte |
| `tests/integration/test_cli.py` | API (CLI) | Aufruf, Exit-Codes, `--quiet` |
| `tests/integration/test_allmydox_contract.py` | Vertrag | `allmydox.extractor.extract` liest die TXT (läuft, wenn allmydox neben addTxtFile liegt; CI checkt es aus) |
| `tests/integration/test_gui_smoke.py` | E2E (GUI) | Fenster baut auf, ein Lauf über den Worker-Thread (offscreen) |

Nicht vorgesehen, mit Begründung: Last-/Performancetests (Q-8 ist nur Richtwert, OCR-Dauer hängt an der Hardware), Berechtigungstests (keine Rollen), Installationstests (Setup-Skripte werden manuell geprüft).

OCR-Tests sind mit `needs_ocr` markiert und werden ohne Tesseract als *skipped* gemeldet, nie als bestanden. CI: `.github/workflows/tests.yml` (Ubuntu, Python 3.10 und 3.13, Tesseract `deu`).

Rückverfolgbarkeit: [traceability.md](traceability.md).

## ADR-006 (Merkliste, v0.2.0)
| Datei | Art | Prüft |
|---|---|---|
| `tests/unit/test_skiplist.py` | Unit/Negativ | Laden/Speichern, Gültigkeit nach mtime/size/lang/min_words, defekte JSON wird ignoriert, leere Liste löscht Datei, verwaiste Einträge entfallen |
| `tests/integration/test_runner.py` (erweitert) | Integration | Q-9: zweiter Lauf ruft OCR nicht auf (gezählt per monkeypatch auf `ocr.ocr_image`), geändertes Bild wird neu geprüft, `--force`/`--no-skip-list` umgehen die Liste, Fehler und Probeläufe werden nicht gemerkt, Bild mit Text verlässt die Liste, gemerkte Dateien auch ohne Tesseract übersprungen, Merkdatei nie als Quelle, schreibgeschützter Ordner und defekte Liste brechen nicht ab |
| `tests/integration/test_cli.py` (erweitert) | API | `--no-skip-list` |
| `tests/integration/test_allmydox_contract.py` (erweitert) | Vertrag | allmydox' Standard-Endungen erfassen `.addtxtfile-skip.json` nicht |
