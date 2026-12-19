# 2. Randbedingungen

- **Sprache:** Python ≥ 3.9 (wie allmydox).
- **Plattformen:** Windows und Linux (allmydox und findethedox laufen auf beiden; die PPT-/Sparx-Exporter sind Windows-only, addTxtFile soll das nicht sein).
- **Schnittstelle zu allmydox:** ausschließlich über das Dateisystem (`.txt`, UTF-8). allmydox wird **nicht** geändert.
- **allmydox-Textleser:** liest eine `.txt` als *eine* Seite (`[(1, text)]`). Seitennummern aus PDFs gehen dadurch verloren (siehe Kap. 11).
- **Bestehende Abhängigkeiten der Suite:** PyMuPDF (`fitz`) und PyQt6 sind bereits im Einsatz und dürfen wiederverwendet werden.
- **Neue externe Abhängigkeit:** eine OCR-Engine (Vorschlag: Tesseract, siehe ADR-002). Das ist die einzige nicht per `pip` installierbare Komponente.
- **Konventionen:** AGENTS.md (arc42 unter `doxs/`, ADRs, Draft-PR, Freigabe vor Implementierung). Doku auf Deutsch.
