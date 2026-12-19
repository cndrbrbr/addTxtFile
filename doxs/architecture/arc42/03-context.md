# 3. Kontextabgrenzung

```mermaid
flowchart LR
    U[Anwender] -->|Ordner wählen| A[addTxtFile]
    FS[(Dokumentordner:<br/>Bilder, Scan-PDFs, SQLite-DBs)] -->|lesen| A
    A -->|"&lt;quelle&gt;.txt daneben schreiben"| FS
    T[Tesseract OCR] <-->|Bild → Text| A
    FS -->|rglob *.txt, *.pdf, ...| M[allmydox]
    M --> DB[(allmydox.db)]
    DB --> F[findethedox]
```

| Nachbar | Richtung | Schnittstelle |
|---|---|---|
| Dokumentordner | lesen + schreiben | Dateisystem; neue Dateien `<name>.<ext>.txt` (ADR-001) |
| Tesseract | Aufruf | `pytesseract` → Tesseract-Binary, Sprachdaten `deu`, `eng` |
| allmydox | indirekt | liest die erzeugten `.txt` bei seinem nächsten Lauf |
| exportPowerpointSlides / manageSparxRepos | keine | erzeugen bereits eigene TXT; deren PNGs/QEA sollen nicht doppelt konvertiert werden (Kap. 8.3) |
