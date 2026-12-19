# 4. Lösungsstrategie

| Ziel | Ansatz |
|---|---|
| Ein Werkzeug, mehrere Quelltypen | Registry von **Konvertern**, je Konverter: Endungen, `can_convert(path)`, `convert(path) -> str` |
| Lose Kopplung zu allmydox | Ergebnis ist nur eine Textdatei neben der Quelle (ADR-001) |
| OCR | Tesseract über `pytesseract` (ADR-002) |
| Scan-PDF-Erkennung | PyMuPDF: Seiten mit < 20 Zeichen Textebene gelten als gescannt; nur diese werden OCR'd (ADR-003) |
| Datenbanken | v0.1 nur SQLite über Python-`sqlite3`, read-only (`mode=ro`) (ADR-004) |
| Inkrementell | Ziel-TXT wird übersprungen, wenn sie neuer als die Quelle ist |
| Bedienung | CLI (`main.py`) als Kern, dazu eine schlanke PyQt6-GUI analog allmydox (ADR-005) |
