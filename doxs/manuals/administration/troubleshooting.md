# Fehlerbehebung

| Meldung / Bild | Ursache | Lösung |
|---|---|---|
| `Tesseract nicht gefunden` | Tesseract nicht installiert oder nicht im PATH | Installieren (siehe installation.md) oder `TESSERACT_CMD` setzen. SQLite läuft trotzdem. |
| `TesseractError … Failed loading language 'deu'` | Sprachpaket fehlt | Linux `sudo apt install tesseract-ocr-deu`; Windows Installer erneut mit *German* |
| `PDF ist passwortgeschützt` | verschlüsselte PDF | Ohne Passwort-Schutz speichern oder ignorieren |
| `Schreiben fehlgeschlagen: Permission denied` | keine Schreibrechte im Ordner | Rechte prüfen; Netzlaufwerk ggf. lokal kopieren |
| `übersprungen (zu wenig Text erkannt …)` | Foto ohne Schrift, schlechte Qualität oder weniger als 3 Wörter | erwartet; bei Scans Auflösung ≥ 300 dpi prüfen |
| `übersprungen (gemerkt: …)` | Datei lieferte bei einem früheren Lauf keinen Text und ist unverändert | erwartet; `--force` oder Merkdatei löschen, um neu zu prüfen |
| `Hinweis … Merkliste nicht gespeichert` | keine Schreibrechte im Ordner | nur Laufzeit betroffen; Rechte prüfen |
| `Hinweis … Merkliste unlesbar, wird ersetzt` | `.addtxtfile-skip.json` beschädigt | keine Aktion nötig |
| `übersprungen (PDF hat Textebene …)` | PDF ist kein Scan | erwartet, allmydox liest sie direkt |
| `übersprungen (Export-Ordner …)` | Bild aus exportPowerpointSlides/manageSparxRepos | erwartet (arc42 8.3) |
| `übersprungen (keine SQLite-Datei)` | z. B. Windows `Thumbs.db` | erwartet |
| GUI startet nicht: `libEGL.so.1` fehlt (Linux) | Qt-Systembibliotheken fehlen | `sudo apt install libegl1 libxkbcommon0` |
| OCR-Text voller Fehler | Sprache falsch | `--lang` anpassen, z. B. `--lang eng` |
