# Changelog

## 0.2.0 – 2026-12-20
- Merkliste `.addtxtfile-skip.json` je Ordner: Bilder und Scan-PDFs ohne verwertbaren Text werden bei Folgeläufen nicht erneut per OCR geprüft (ADR-006).
- Neue Option `--no-skip-list`, GUI-Häkchen „Bilder ohne Text merken“, Log-Meldungen `gemerkt` und `Hinweis`.

## 0.1.0 – 2026-12-19
- Erste Version: Bilder und gescannte PDF-Seiten (Tesseract-OCR) sowie SQLite-Datenbanken werden zu `<datei>.<ext>.txt` neben der Quelle.
- Inkrementelle Läufe, Ausschluss von allmydox-/findethedox-Datenbanken und Export-Ordnern der Suite.
- CLI `main.py convert`, PyQt6-GUI `gui.py`, Setup-/Startskripte für Windows und Linux.
- pytest-Suite und GitHub-Actions-Workflow.
