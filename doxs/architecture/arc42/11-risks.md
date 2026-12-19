# 11. Risiken und technische Schulden

| Risiko | Auswirkung | Maßnahme |
|---|---|---|
| OCR-Qualität bei Fotos/Handschrift schlecht | Rauschen in der Wortwolke | Mindest-Wortzahl, Sprachwahl; später Konfidenz-Schwelle |
| Seitenbezug geht verloren (allmydox liest TXT als Seite 1) | findethedox springt nicht zur richtigen PDF-Seite | `\f` als Seitentrenner schon jetzt schreiben; Folge-Änderung in allmydox möglich (offen) |
| findethedox öffnet die `.txt`, nicht das Original | Anwender sieht OCR-Text statt Bild | Dateiname `foto.jpg.txt` macht Quelle erkennbar; Folge-Änderung in findethedox möglich (offen) |
| Pillow-Standardschrift ohne Umlaute | nur Testdaten betroffen | Tests nutzen DejaVu/Arial (CI installiert `fonts-dejavu-core`) |
| Doppel-Indexierung mit anderen Exportern | verzerrte Häufigkeiten | Ausschlüsse Kap. 8.3 |
| Schreibrechte im Dokumentordner fehlen (z.B. Netzlaufwerk) | keine Ausgabe | Fehler je Datei; alternativer Ausgabeordner wäre neue Entscheidung |
| Bilder/Scans ohne Text bekommen keine TXT und werden deshalb bei **jedem** Lauf erneut per OCR geprüft | lange Folgeläufe bei großen Fotoordnern | offen: Merkliste übersprungener Dateien (z. B. versteckte Datei je Ordner) wäre eine neue Entscheidung; bis dahin `--types` nutzen |
| Große SQLite-DBs | lange Laufzeit, riesige TXT | `--max-rows` |
| Tesseract als Fremdinstallation | Setup-Hürde unter Windows | Prüfung + Anleitung im Admin-Handbuch |
