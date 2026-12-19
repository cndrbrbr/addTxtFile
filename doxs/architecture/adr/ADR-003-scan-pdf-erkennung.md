# ADR-003: Scan-PDF-Erkennung seitenweise mit PyMuPDF

**Status:** Proposed

## Kontext
allmydox liest PDFs mit PyMuPDF und überspringt Seiten ohne Text. Diese Seiten sollen per OCR ergänzt werden, ohne Text-PDFs doppelt zu indexieren.

## Entscheidung
Eine Seite gilt als gescannt, wenn `page.get_text().strip()` weniger als 20 Zeichen hat. Eine PDF wird konvertiert, wenn mindestens eine Seite gescannt ist; in die TXT kommt **nur der OCR-Text dieser Seiten**. Rendern mit 300 dpi.

## Alternativen
- Ganze PDF OCR'en, sobald eine Seite leer ist – erzeugt Duplikate der Textseiten.
- Nur PDFs ohne jeglichen Text – verpasst gemischte Dokumente (z. B. Anschreiben getippt, Anlagen gescannt).

## Begründung
Ergänzt genau das, was allmydox fehlt. PyMuPDF ist in der Suite bereits Abhängigkeit.

## Konsequenzen
Schwellwert 20 ist eine Schätzung und per Option einstellbar.
