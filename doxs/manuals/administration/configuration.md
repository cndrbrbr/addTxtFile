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
| `--include-qea` | aus | Sparx-EA-Dateien `.qea/.qeax` wie SQLite auslesen |
| `-q`, `--quiet` | aus | Nur Fehler und Statistik ausgeben |

Exit-Codes: `0` Lauf beendet (auch wenn einzelne Dateien Fehler hatten), `2` falscher Aufruf (kein Ordner, unbekannter Typ).

## Umgebungsvariablen
| Variable | Wirkung |
|---|---|
| `TESSERACT_CMD` | Vollständiger Pfad zu `tesseract`/`tesseract.exe`, falls nicht im PATH bzw. nicht im Standardordner |
| `QT_QPA_PLATFORM=offscreen` | nur für Tests ohne Bildschirm |

## Fest eingebaute Regeln (arc42 Kap. 8)
- Bilder < 32 px werden übersprungen, OCR-Ergebnisse mit < 3 Wörtern verworfen.
- PDF-Seiten werden mit 300 dpi gerendert.
- Bilder in Ordnern (oder deren Unterordnern), die `Alle_Folientexte.txt` oder `names.txt` enthalten, werden übersprungen.
- SQLite-Dateien mit den Tabellen `documents` + `nouns` (allmydox) und `*.cache.db` (findethedox) werden nie ausgelesen.
