# ADR-004: Datenbanken – v0.1 nur SQLite

**Status:** Proposed

## Kontext
Auftrag: „SQLite/andere DB-Inhalte“. Andere Formate (Access `.mdb/.accdb`, Server-DBs wie PostgreSQL/MySQL) haben sehr unterschiedliche Zugänge.

## Entscheidung
v0.1 unterstützt nur Datei-DBs im SQLite-Format, geöffnet read-only per `file:...?mode=ro` mit Python-Standardbibliothek. Weitere DB-Typen werden je als eigener Konverter mit eigenem ADR ergänzt.

## Alternativen
- Access über `pyodbc` + Microsoft Access Database Engine – Windows-only, Treiberinstallation.
- Server-DBs – brauchen Zugangsdaten, passen nicht zum Modell „Datei neben Quelle“.

## Begründung
Ohne neue Abhängigkeiten, plattformunabhängig, deckt den genannten Hauptfall ab.

## Konsequenzen
Welche weiteren DB-Typen gebraucht werden, ist offen (Frage Q2).
