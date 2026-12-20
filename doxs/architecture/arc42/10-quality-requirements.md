# 10. Qualitätsanforderungen

| ID | Szenario | Akzeptanzkriterium |
|---|---|---|
| Q-1 | Ordner mit 1 Bild, 1 Scan-PDF, 1 Text-PDF, 1 SQLite-DB | genau 3 neue `.txt`; Text-PDF unberührt |
| Q-2 | Zweiter Lauf ohne Änderungen | 0 Dateien geschrieben |
| Q-3 | Quelle danach geändert | nur diese eine TXT neu |
| Q-4 | allmydox.db im Ordner | wird nicht konvertiert |
| Q-5 | Defekte Datei | Fehler im Log, Lauf läuft weiter, Exit-Code 0 bei Teilfehlern, 2 bei falschem Aufruf |
| Q-6 | Quellen | Prüfsumme aller Quelldateien vor/nach Lauf identisch |
| Q-7 | Tesseract fehlt | klare Meldung; SQLite-Konvertierung läuft trotzdem |
| Q-9 *(geplant, ADR-006)* | Zweiter Lauf über Ordner mit textlosen Bildern | 0 OCR-Aufrufe; nach Änderung eines Bildes genau 1 |
| Q-8 | Durchsatz (Richtwert) | Bild A4/300 dpi < 5 s auf üblichem Laptop *(Annahme)* |
