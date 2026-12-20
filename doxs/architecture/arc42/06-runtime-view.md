# 6. Laufzeitsicht (Stand v0.1.0)

```mermaid
sequenceDiagram
    participant U as Anwender
    participant R as runner
    participant C as Konverter
    participant O as output
    U->>R: convert(ordner)
    loop jede Datei (rglob)
        R->>R: Ausschluss? (eigene .txt, allmydox.db, Export-Ordner)
        R->>C: can_convert(datei)
        alt nein (z.B. PDF mit Textebene)
            R-->>U: übersprungen
        else ja
            R->>O: is_up_to_date(datei)?
            alt aktuell und nicht --force
                R-->>U: übersprungen (unverändert)
            else gemerkt in .addtxtfile-skip.json (ADR-006)
                R-->>U: übersprungen (gemerkt)
            else
                R->>C: convert(datei)
                C-->>R: text
                R->>O: write_atomic(datei.ext.txt, text)
                R-->>U: geschrieben
            end
        end
    end
    R-->>U: Statistik
```

Fehler bei einer Datei (defektes Bild, verschlüsselte PDF, gesperrte DB) werden protokolliert; der Lauf geht mit der nächsten Datei weiter. Leerer Text → keine Datei. Fehlt Tesseract, werden nur die OCR-Dateien als Fehler gemeldet; SQLite läuft weiter (Q-7). Die GUI ruft denselben `runner` in einem `QThread` auf und kann nach der aktuellen Datei abbrechen.
