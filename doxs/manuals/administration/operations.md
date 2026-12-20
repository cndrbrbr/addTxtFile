# Betrieb

## Typischer Ablauf
```bash
python3 main.py convert /daten/projekt      # 1. TXT erzeugen
cd ../allmydox && python3 main.py process /daten/projekt   # 2. indexieren (.txt ist Standard)
```
addTxtFile ist idempotent: Wiederholte Läufe schreiben nur für neue oder geänderte Quellen. Es kann daher z. B. per Aufgabenplanung/cron vor allmydox laufen:
```cron
0 2 * * *  cd /opt/addTxtFile && python3 main.py convert /daten/projekt -q >> /var/log/addtxtfile.log 2>&1
```

## Logging und Monitoring
Ausgabe auf stdout/stderr (GUI: Logfenster), je Datei eine Zeile `geschrieben | übersprungen (Grund) | Fehler (Meldung)`, dazu ggf. `Hinweis` zur Merkliste (zählt nicht als Fehler), am Ende `Fertig: X geschrieben, Y übersprungen, Z Fehler.` Fehlerzeilen gehen auf stderr. Es gibt keine Logdatei; bei Bedarf umleiten (siehe cron-Beispiel). Zu überwachen ist die Fehlerzahl in der Schlusszeile.

## Datensicherung
addTxtFile hält keine eigenen Daten. Die TXT lassen sich jederzeit neu erzeugen und müssen nicht gesichert werden. Quellen werden nur gelesen.

## Wartung
- Bilder ohne Text werden in `.addtxtfile-skip.json` gemerkt und bei Folgeläufen nicht erneut OCR'd. Nach Änderungen an Tesseract (nicht an `--lang`) diese Listen per `--force` neu aufbauen lassen.
- Nach Tesseract-Updates oder neuen Sprachpaketen einmal mit `--force` laufen lassen.
- Laufzeit: OCR dauert je Bild/Seite einige Sekunden; große Scan-Archive über Nacht konvertieren.
