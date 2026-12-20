# Erste Schritte

Voraussetzung: addTxtFile und Tesseract sind installiert (siehe Administratorhandbuch).

## Mit der Oberfläche
1. `start.bat` (Windows) bzw. `bash start.sh` (Linux) starten.
2. Unten im Fenster steht, ob Tesseract gefunden wurde.
3. **Ordner…** klicken und den Dokumentordner wählen.
4. Gewünschte Typen angekreuzt lassen: *Bilder (OCR)*, *Gescannte PDFs (OCR)*, *SQLite-Datenbanken*.
5. **Start** klicken. Im Log erscheint je Datei `geschrieben`, `übersprungen (Grund)` oder `Fehler`. **Abbrechen** stoppt nach der aktuellen Datei.
6. Danach den Ordner wie gewohnt mit allmydox indexieren und in findethedox öffnen.

*Bilder ohne Text merken* (Standard an) sorgt dafür, dass Fotos ohne Schrift beim nächsten Lauf nicht noch einmal geprüft werden.

*Alles neu erzeugen* ankreuzen, wenn alle Textdateien unabhängig vom Datum neu entstehen sollen. *OCR-Sprachen* ist standardmäßig `deu+eng`.

## Mit der Kommandozeile
```bash
python3 main.py convert "C:\Projekte\Alpha"          # Windows: python
python3 main.py convert ~/Projekte/Alpha --dry-run    # nur anzeigen
python3 main.py convert ~/Projekte/Alpha --types sqlite
```
Alle Optionen: `python3 main.py convert --help`.

## Arbeitsablauf in der Suite
```mermaid
flowchart LR
    A[addTxtFile: TXT erzeugen] --> B[allmydox: indexieren] --> C[findethedox: Wortwolke]
```
