# Konfiguration

Es gibt keine Konfigurationsdatei; alles wird per Kommandozeile bzw. GUI gesetzt.

## Kommandozeile
```
python3 main.py convert <ordner> [Optionen]
```
| Option | Standard | Wirkung |
|---|---|---|
| `--types image,pdf,sqlite` | alle | Welche Quelltypen konvertiert werden |
| `--lang deu+eng` | `deu+eng` | Tesseract-Sprachen (`+` verbindet mehrere; installierte Sprachen zeigt `setup`) |
| `--force` | aus | Auch TXT neu erzeugen, die neuer als die Quelle sind |
| `--dry-run` | aus | Nur anzeigen, was geschrieben würde |
| `--max-rows N` | 100000 | Maximale Zeilen je SQLite-Tabelle |
| `--pdf-min-chars N` | 20 | PDF-Seiten mit weniger Textzeichen gelten als gescannt (ADR-003) |
| `--no-skip-list` | aus | Bilder/Scans ohne Text nicht merken, sondern bei jedem Lauf neu per OCR prüfen (ADR-006) |
| `--include-qea` | aus | Sparx-EA-Dateien `.qea/.qeax` wie SQLite auslesen |
| `-q`, `--quiet` | aus | Nur Fehler und Statistik ausgeben |

Exit-Codes: `0` Lauf beendet (auch wenn einzelne Dateien Fehler hatten), `2` falscher Aufruf (kein Ordner, unbekannter Typ).

## Umgebungsvariablen
| Variable | Wirkung |
|---|---|
| `TESSERACT_CMD` | Vollständiger Pfad zu `tesseract`/`tesseract.exe`, falls nicht im PATH bzw. nicht im Standardordner |
| `QT_QPA_PLATFORM=offscreen` | nur für Tests ohne Bildschirm |

## Merkliste `.addtxtfile-skip.json` (ADR-006)
In jedem Ordner, in dem Bilder oder Scan-PDFs ohne verwertbaren Text liegen, legt addTxtFile die versteckte JSON-Datei `.addtxtfile-skip.json` an (unter Windows mit Attribut *versteckt*). Ein Eintrag gilt, solange Änderungszeit und Größe der Quelle sowie `--lang` und die Mindestwortzahl gleich bleiben. Fehler werden nie gemerkt. `--force` prüft alles neu und baut die Liste neu auf. Die Datei darf jederzeit gelöscht werden; dann wird beim nächsten Lauf neu geprüft.

## Fest eingebaute Regeln (arc42 Kap. 8)
- Bilder < 32 px werden übersprungen, OCR-Ergebnisse mit < 3 Wörtern verworfen.
- PDF-Seiten werden mit 300 dpi gerendert.
- Bilder in Ordnern (oder deren Unterordnern), die `Alle_Folientexte.txt` oder `names.txt` enthalten, werden übersprungen.
- SQLite-Dateien mit den Tabellen `documents` + `nouns` (allmydox) und `*.cache.db` (findethedox) werden nie ausgelesen.
