# Teststrategie (geplant)

Framework: **pytest** (neu, da in der Suite noch kein Testframework existiert). Testdaten werden in den Tests erzeugt (Pillow zeichnet Text in Bilder, PyMuPDF baut PDFs aus Bildern, `sqlite3` baut DBs) – keine produktiven Daten im Repo.

| Test | Art | Prüft |
|---|---|---|
| `test_output.py` | Unit | Zielpfad `x.jpg → x.jpg.txt`, Aktualität per mtime, atomares Schreiben |
| `test_sqlite.py` | Unit | Textspalten, BLOB/Zahlen ignoriert, `--max-rows`, read-only (Datei-Hash unverändert), allmydox.db erkannt und ausgeschlossen |
| `test_pdf_scan.py` | Unit | Text-PDF → kein Ziel; Bild-PDF → OCR-Text; gemischt → nur Scan-Seiten, `\f`-Trenner |
| `test_image.py` | Unit | gerendertes „Rechnung Müller“ wird erkannt; Bild ohne Text → keine Datei |
| `test_runner.py` | Integration/E2E | Q-1 bis Q-6 aus Kap. 10 auf temporärem Ordner |
| `test_allmydox_contract.py` | Integration | erzeugte TXT wird von `allmydox.extractor.extract` gelesen (nur wenn allmydox daneben ausgecheckt ist, sonst skip) |
| `test_negative.py` | Negativ | defektes Bild, verschlüsselte PDF, keine Schreibrechte, Tesseract fehlt |

OCR-Tests werden mit `pytest.mark.skipif(no tesseract)` markiert und im Bericht als *nicht ausgeführt* ausgewiesen, falls Tesseract fehlt. CI: GitHub Actions auf Ubuntu mit `apt install tesseract-ocr tesseract-ocr-deu`.

## Rückverfolgbarkeit
Anforderung (Kap. 1.1/10) → Baustein (Kap. 5) → Test (Tabelle oben). Eine ausführliche `traceability.md` folgt mit der Implementierung.
