# addTxtFile – Benutzerhandbuch (v0.2.0)

## Einführung
Fotos von Whiteboards, eingescannte Briefe und Datenbanken tauchen in der Wortwolke von findethedox normalerweise nicht auf, weil allmydox darin keinen Text findet. addTxtFile liest den Text heraus und legt ihn als Textdatei direkt daneben. Nach dem nächsten allmydox-Lauf sind die Inhalte durchsuchbar.

## Zielgruppen
| Persona | Typische Aufgabe |
|---|---|
| **Projektleiterin Anna** | hat einen Projektordner mit Scans (Verträge, Rechnungen) und Whiteboard-Fotos und will sie in findethedox finden |
| **Entwickler Ben** | hat SQLite-Datenbanken einer Fachanwendung und will deren Begriffe mit den Dokumenten verknüpfen |

## Inhalt
- [Erste Schritte](getting-started.md)
- Funktionen: [Bilder](features/bilder-ocr.md) · [Gescannte PDFs](features/scan-pdf-ocr.md) · [SQLite-Datenbanken](features/sqlite.md)
- [Fehlermeldungen, Einschränkungen, FAQ, Glossar](reference.md)

## Funktionsübersicht
| Funktion | Ergebnis |
|---|---|
| Texterkennung in Bildern | `foto.jpg` → `foto.jpg.txt` |
| Texterkennung in gescannten PDFs | `scan.pdf` → `scan.pdf.txt` (nur die gescannten Seiten) |
| Text aus SQLite-Datenbanken | `daten.db` → `daten.db.txt` |
| Inkrementell | Zweiter Lauf erzeugt nur Neues; Bilder ohne Text werden gemerkt |

Nicht zutreffend: Dateneingabe, Visualisierung und Zusammenarbeit finden in findethedox statt; addTxtFile hat dafür keine eigenen Funktionen.
