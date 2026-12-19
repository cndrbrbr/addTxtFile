# Sicherheit

- Quellen werden nur gelesen; SQLite wird mit `mode=ro` geöffnet (Test `test_read_only_source_unchanged`, Q-6).
- **Die TXT enthält den Klartext der Quelle.** Datenbankinhalte (z. B. Kundendaten) liegen danach als lesbare Datei im Ordner und im allmydox-Index. Nur Ordner konvertieren, deren Inhalt alle Leser des Ordners sehen dürfen; Dateirechte der TXT entsprechen den Standardrechten des Ordners, nicht denen der Quelle.
- Passwortgeschützte PDFs werden nicht geöffnet (Fehlermeldung), es werden keine Passwörter abgefragt oder gespeichert.
- Keine Netzwerkzugriffe zur Laufzeit; Tesseract läuft lokal.
- Tesseract wird als externer Prozess aufgerufen; der Pfad kommt aus `TESSERACT_CMD`, PATH oder dem Programme-Ordner. `TESSERACT_CMD` nur auf vertrauenswürdige Programme setzen.
