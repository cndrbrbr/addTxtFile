# 7. Verteilungssicht

Lokale Desktop-Installation wie allmydox: Repository klonen, `setup.bat` / `setup.sh` installiert Python-Pakete (`pytesseract`, `Pillow`, `pymupdf`, `PyQt6`), `start.bat` / `start.sh` startet die GUI.

Tesseract wird **außerhalb** von pip installiert:

| OS | Installation (geplant im Admin-Handbuch) |
|---|---|
| Windows | Installer von UB Mannheim, Sprachpaket Deutsch auswählen; Pfad wird automatisch unter `C:\Program Files\Tesseract-OCR` gesucht |
| Linux | `sudo apt install tesseract-ocr tesseract-ocr-deu` |

`setup.*` installiert `requirements.txt`, prüft, ob Tesseract gefunden wird, und gibt sonst einen Hinweis aus (installiert es nicht selbst).
