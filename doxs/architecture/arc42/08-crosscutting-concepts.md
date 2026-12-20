# 8. Querschnittliche Konzepte

## 8.1 Ausgabeformat
- UTF-8, `\n`, kein BOM.
- **Kein Kopf mit Metadaten** im Text, damit Pfade/Dateinamen nicht als Substantive in allmydox landen. *(Annahme – offene Frage Q4)*
- PDF: Seiten durch Leerzeile + Formfeed `\f` getrennt (allmydox ignoriert `\f`; erlaubt später seitengenaue Indexierung).
- SQLite: je Tabelle ein Block `Tabelle <name>`, danach je Zeile die nicht-leeren Textwerte, durch ` | ` getrennt. *Umsetzung:* maßgeblich ist der Typ des Werts (SQLite ist dynamisch typisiert), nur `str`-Werte; Zahlen, BLOBs, IDs entfallen.

## 8.2 Idempotenz
Ziel wird übersprungen, wenn `mtime(ziel) >= mtime(quelle)`. `--force` erzwingt Neuerzeugung. Schreiben erfolgt atomar (`.tmp` + `os.replace`), damit allmydox nie eine halbe Datei liest.

*Merkliste (ADR-006, umgesetzt in v0.2.0):* Bilder und Scan-PDFs, die ohne TXT übersprungen wurden, stehen in einer Merkdatei `.addtxtfile-skip.json` im jeweiligen Ordner (mtime, Größe, Grund, Sprache, Mindestwortzahl). Unveränderte Einträge werden ohne OCR übersprungen; `--force` oder `--no-skip-list` umgehen das. Die Liste wird je Ordner geschrieben, sobald der Lauf den Ordner verlässt, spätestens am Ende (auch bei Abbruch). Hinweise dazu erscheinen im Log als `Hinweis` und zählen nicht in die Statistik.

## 8.3 Ausschlüsse (Doppel-Indexierung vermeiden)
| Regel | Grund |
|---|---|
| Dateien `*.txt` werden nie als Quelle betrachtet | eigene Ausgabe |
| SQLite-DBs mit den Tabellen `documents` + `nouns` (allmydox.db) und `*.cache.db` (findethedox) | sonst indexiert allmydox seinen eigenen Index |
| `.qea/.qeax` (Sparx EA, technisch SQLite) standardmäßig aus | manageSparxRepos erzeugt bereits `names.txt` *(Annahme, Q3)* |
| PDFs mit Textebene auf allen Seiten | allmydox liest sie direkt |
| Bilder in Ordnern, die bereits eine Export-TXT von exportPowerpointSlides/manageSparxRepos enthalten (`Alle_Folientexte.txt`, `names.txt`) | Folien-/Diagrammtext ist schon vorhanden *(Annahme, Q3)* |
| Bilder kleiner 32×32 px | Icons, kein sinnvoller Text |

## 8.4 Limits
- SQLite: max. 100 000 Zeilen je Tabelle (konfigurierbar `--max-rows`), Hinweis im Log bei Kappung.
- OCR-Ergebnis wird verworfen, wenn < 3 Wörter erkannt werden (Fotos ohne Text erzeugen sonst Datenmüll).

## 8.5 Logging
Konsole bzw. GUI-Log, je Datei eine Zeile: `geschrieben | übersprungen (Grund) | Fehler (Meldung)`; am Ende Statistik.
