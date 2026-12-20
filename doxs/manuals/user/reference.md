# Fehlermeldungen, Einschränkungen, FAQ, Glossar

## Fehlermeldungen
| Im Log | Bedeutung | Was tun |
|---|---|---|
| `übersprungen (unverändert)` | TXT ist aktuell | nichts; *Alles neu erzeugen* erzwingt es |
| `übersprungen (gemerkt: …)` | Datei hatte schon beim letzten Mal keinen Text und ist unverändert | nichts; *Alles neu erzeugen* prüft erneut |
| `übersprungen (zu wenig Text erkannt …)` | im Bild/Scan weniger als 3 Wörter gefunden | nichts |
| `Fehler (Tesseract nicht gefunden …)` | OCR nicht installiert | Administrator fragen |
| `Fehler (PDF ist passwortgeschützt)` | verschlüsselte PDF | ungeschützte Kopie verwenden |
| `Fehler (Schreiben fehlgeschlagen …)` | keine Schreibrechte im Ordner | Rechte prüfen lassen |

Weitere: [Administratorhandbuch – Fehlerbehebung](../administration/troubleshooting.md).

## Einschränkungen
- Handschrift und sehr kleine Schrift werden schlecht erkannt.
- Nur SQLite, keine anderen Datenbanken.
- In findethedox öffnet ein Treffer die TXT, nicht das Original.
- Seitenzahlen gescannter PDFs gehen im Index verloren.

## FAQ
**Werden meine Dateien verändert?** Nein, nur neue `.txt` werden angelegt.
**Wie werde ich die TXT wieder los?** Alle Dateien mit doppelter Endung (`*.jpg.txt`, `*.pdf.txt`, `*.db.txt` …) löschen und neu indexieren.
**Was ist die Datei `.addtxtfile-skip.json`?** Eine Merkliste der Bilder ohne Text, damit Folgeläufe schneller sind. Sie darf gelöscht werden.
**Warum fehlt eine PDF?** Sie hat bereits eine Textebene; allmydox liest sie direkt.

## Glossar
Siehe [arc42 Kap. 12](../../architecture/arc42/12-glossary.md).
