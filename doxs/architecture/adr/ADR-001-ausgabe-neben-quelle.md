# ADR-001: Ausgabe als `<datei>.<ext>.txt` neben der Quelle

**Status:** Proposed

## Kontext
allmydox durchsucht einen Ordner rekursiv nach bekannten Endungen und indexiert `.txt`. Der Auftrag lautet, die TXT „neben die Quelle“ zu schreiben.

## Entscheidung
Für `scan.pdf` entsteht `scan.pdf.txt`, für `foto.jpg` entsteht `foto.jpg.txt`, im selben Ordner.

## Alternativen
1. `scan.txt` (Endung ersetzen) – kollidiert bei `bericht.pdf` + `bericht.jpg` oder mit einer vorhandenen `bericht.txt`.
2. Separater Ausgabeordner (wie exportPowerpointSlides mit Zeitstempel-Ordnern) – Bezug zur Quelle schwerer erkennbar, widerspricht dem Auftrag.
3. Unterordner `.addtxt/` – allmydox würde ihn mit indexieren, aber Bezug ebenfalls weniger sichtbar.

## Begründung
Eindeutig, kollisionsfrei, Quelle bleibt im Dateinamen sichtbar, keine Änderung an allmydox nötig.

## Konsequenzen
- In findethedox erscheint die TXT als eigenes Dokument; „Öffnen“ öffnet die TXT, nicht das Original.
- Erzeugte TXT lassen sich am Muster `*.<quellendung>.txt` erkennen und gezielt löschen.
