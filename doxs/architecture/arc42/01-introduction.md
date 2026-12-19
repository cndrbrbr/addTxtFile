# 1. Einführung und Ziele

> Status: **implementiert in v0.1.0** (Entwurf freigegeben mit PR #1). Abweichungen vom Entwurf sind in den Kapiteln als *Umsetzung* vermerkt.

## 1.1 Aufgabenstellung

addTxtFile macht Inhalte, die allmydox heute nicht lesen kann, für die findthedocx-Suite durchsuchbar. Es läuft rekursiv über einen Ordner und schreibt für jede geeignete Quelldatei eine **Textdatei direkt neben die Quelle**. allmydox indexiert diese `.txt`-Dateien anschließend wie jedes andere Dokument (`extractor._extract_txt`), findethedox zeigt sie in der Wortwolke.

Erste Version (v0.1) deckt ab:

| Quelle | Endungen | Verfahren |
|---|---|---|
| Bilder | `.png .jpg .jpeg .tif .tiff .bmp .gif .webp` | OCR |
| Gescannte PDFs | `.pdf` ohne (ausreichende) Textebene | Seiten rendern + OCR |
| SQLite-Datenbanken | `.db .sqlite .sqlite3` | Text-Spalten aller Tabellen auslesen |

## 1.2 Qualitätsziele

| Prio | Ziel | Bedeutung |
|---|---|---|
| 1 | Keine Veränderung der Quellen | Quellen werden nur gelesen; DBs read-only geöffnet |
| 2 | Wiederholbar / inkrementell | Zweiter Lauf erzeugt nichts neu, wenn sich die Quelle nicht geändert hat |
| 3 | Keine Doppel-Indexierung | Was allmydox schon lesen kann (PDF mit Textebene), wird nicht nochmals erzeugt |
| 4 | Einfache Installation | Gleiche Setup-/Start-Skripte wie allmydox (Windows + Linux) |

## 1.3 Stakeholder

| Rolle | Erwartung |
|---|---|
| Entwickler/Betreiber (cndrbrbr) | Fügt sich in die Pipeline Konverter → allmydox → findethedox ein |
| Fachanwender | Bilder, Scans und Datenbankinhalte tauchen in der Wortwolke auf |
