# ADR-002: OCR mit Tesseract über pytesseract

**Status:** Proposed

## Kontext
Bilder und Scan-PDFs brauchen OCR, offline, auf Windows und Linux, Deutsch und Englisch.

## Entscheidung
Tesseract 5 als Engine, angesprochen über `pytesseract`; Standardsprachen `deu+eng`, wählbar per `--lang`.

## Alternativen
| Option | Pro | Contra |
|---|---|---|
| **Tesseract** | bewährt, schnell auf CPU, klein, gute deutsche Modelle | separate Installation (kein pip) |
| EasyOCR | rein pip | zieht PyTorch (> 1 GB), langsam ohne GPU |
| PaddleOCR | gute Qualität | schwere Abhängigkeiten, Doku chinesisch-lastig |
| OCRmyPDF | perfekt für PDFs | braucht ebenfalls Tesseract + Ghostscript, deckt Bilder nicht ab |
| Windows.Media.Ocr | in Windows eingebaut | nur Windows |

## Begründung
Kleinster Fußabdruck bei guter Qualität für gedruckten Text; einzige Hürde ist die Installation, die das Admin-Handbuch beschreibt.

## Konsequenzen
Neue externe Abhängigkeit (Tesseract-Binary + `pytesseract`, `Pillow`). Ohne Tesseract laufen nur Nicht-OCR-Konverter.
