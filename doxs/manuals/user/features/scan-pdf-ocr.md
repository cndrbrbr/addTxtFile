# Texterkennung in gescannten PDFs

1. **Name:** Gescannte PDFs (OCR)
2. **Kurzbeschreibung:** findet PDF-Seiten ohne Textebene und erkennt deren Text.
3. **Persona:** Anna (eingescannte Verträge, Rechnungen, Anlagen).
4. **Nutzen:** Scans werden durchsuchbar, ohne dass PDFs verändert werden.
5. **Use Case:** Ein Vertrag besteht aus getipptem Anschreiben und gescannten Anlagen. allmydox liest das Anschreiben selbst; addTxtFile ergänzt nur die Anlagen.
6. **Voraussetzungen:** Tesseract.
7. **Bedienung:** *Gescannte PDFs (OCR)* ankreuzen, Start (bzw. `--types pdf`).
8. **Ergebnis:** `vertrag.pdf.txt` mit dem Text der gescannten Seiten, Seiten durch ein Seitenumbruchzeichen getrennt. PDFs, die vollständig Text enthalten, werden übersprungen.
9. **Fehlerfälle/Einschränkungen:** passwortgeschützte PDFs → Fehler. allmydox ordnet den Text der TXT derzeit Seite 1 zu; die echte PDF-Seite ist in findethedox nicht sichtbar.
