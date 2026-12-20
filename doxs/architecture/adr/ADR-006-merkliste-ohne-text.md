# ADR-006: Merkliste für Quellen ohne verwertbaren Text

**Status:** Proposed

## Kontext
v0.1.0 schreibt für Bilder und Scan-PDFs ohne genug Text (< 3 Wörter) oder unter 32 px keine TXT (arc42 8.1/8.4). Weil keine Ziel-TXT existiert, greift die Aktualitätsprüfung (8.2) nicht, und jeder Folgelauf startet die OCR für diese Dateien erneut. In Fotoordnern ist das der Großteil der Laufzeit (arc42 Kap. 11). Der Entwickler hat am 2026-12-20 entschieden, dass addTxtFile sich solche Dateien merken soll.

## Entscheidung
Je Ordner eine Merkdatei **`.addtxtfile-skip.json`** (UTF-8, JSON), die nur Dateien aus diesem Ordner enthält:

```json
{
  "version": 1,
  "files": {
    "urlaub.jpg": {"mtime": 1766140000.0, "size": 2483112, "reason": "zu wenig Text erkannt (< 3 Wörter)", "lang": "deu+eng", "min_words": 3}
  }
}
```

- **Eintragen:** wenn ein OCR-Konverter (Bild, Scan-PDF) mit `Skip` endet. Fehler (`Fehler …`) und Nicht-OCR-Gründe (Textebene, Export-Ordner, SQLite) werden **nicht** gemerkt; sie sind billig oder sollen beim nächsten Lauf neu versucht werden.
- **Nutzen:** vor der OCR prüft der Runner, ob ein Eintrag existiert und `mtime`, `size`, `lang` und `min_words` gleich sind. Dann `übersprungen (gemerkt: <Grund>)` ohne OCR.
- **Ungültig:** Quelle geändert, andere Sprache oder Mindestwortzahl, oder `--force` → neu prüfen; Ergebnis aktualisiert bzw. entfernt den Eintrag. Entsteht später doch eine TXT, wird der Eintrag gelöscht. Einträge für nicht mehr vorhandene Dateien werden beim Schreiben der Merkdatei entfernt.
- **Schreiben:** einmal je Ordner nach dessen Abarbeitung, atomar (`.tmp` + `os.replace`, wie 8.2). Unter Windows wird das Attribut *versteckt* gesetzt. Ist die Datei leer, wird sie gelöscht.
- **Defekt/unlesbar:** Merkdatei wird ignoriert (Log-Hinweis) und beim Schreiben ersetzt. Schreibschutz → Hinweis im Log, Lauf geht weiter.
- **Abschalten:** Option `--no-skip-list` (GUI: Häkchen „Bilder ohne Text merken“, Standard an). `--force` ignoriert die Merkliste und baut sie neu auf.

## Alternativen
| Option | Contra |
|---|---|
| Leere `foto.jpg.txt` schreiben | allmydox indexiert leere Dokumente mit, Ordner voller Leerdateien |
| Eine zentrale Datei im Benutzerprofil (`~/.addtxtfile/cache.db`) | bricht, wenn Ordner verschoben/umbenannt werden oder auf einem Netzlaufwerk von mehreren Rechnern bearbeitet werden; Pfade fremder Ordner im Profil |
| Eine Merkdatei im Startordner | gilt nur für genau diesen Startordner; Läufe auf Unterordnern sehen sie nicht |
| Hash statt mtime+size | jede Datei müsste gelesen und gehasht werden; mtime+size reicht wie in 8.2 |

## Begründung
Die Merkdatei wandert mit dem Ordner, funktioniert unabhängig vom gewählten Startordner, braucht keine neue Abhängigkeit und ist für allmydox unsichtbar (`.json` liegt nicht in dessen Endungsliste).

## Konsequenzen
- Neue Datei je Ordner, in dem es Bilder/Scans ohne Text gibt. Unter Linux durch den Punkt versteckt, unter Windows per Attribut.
- Neue Option `--no-skip-list`, neues GUI-Häkchen, neue Log-Meldung `übersprungen (gemerkt: …)`.
- Deinstallation: `.addtxtfile-skip.json` kann gefahrlos gelöscht werden (Handbuch).
