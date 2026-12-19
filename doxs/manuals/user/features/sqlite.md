# Text aus SQLite-Datenbanken

1. **Name:** SQLite-Datenbanken
2. **Kurzbeschreibung:** liest alle Textwerte aller Tabellen aus `.db`, `.sqlite`, `.sqlite3`.
3. **Persona:** Ben (Daten einer Fachanwendung).
4. **Nutzen:** Kunden-, Produkt- oder Projektnamen aus der Datenbank erscheinen neben den Dokumenten in der Wortwolke.
5. **Use Case:** Ben legt die Datenbank einer Ticketanwendung in den Projektordner; die Ticket-Titel verknüpfen sich mit den Projektdokumenten.
6. **Voraussetzungen:** keine (kein Tesseract nötig).
7. **Bedienung:** *SQLite-Datenbanken* ankreuzen, Start (bzw. `--types sqlite`).
8. **Ergebnis:** `tickets.db.txt`, je Tabelle ein Block `Tabelle <name>`, darunter je Datensatz die Textwerte mit ` | ` getrennt. Zahlen, Binärdaten und leere Werte fehlen.
9. **Fehlerfälle/Einschränkungen:** Höchstens 100 000 Zeilen je Tabelle (`--max-rows`); im Log steht „gekürzt“. allmydox- und findethedox-Datenbanken werden nie ausgelesen. Sparx-EA-Dateien (`.qea`) nur mit `--include-qea`. Andere Datenbanken (Access, Server-DBs) werden in v0.1 nicht unterstützt. Die Datenbank wird nicht verändert.
