# addTxtFile – Administratorhandbuch (v0.2.0)

## Systemübersicht
addTxtFile ist ein lokales Python-Werkzeug der findthedocx-Suite. Es liest Bilder, gescannte PDFs und SQLite-Datenbanken und legt daneben `<datei>.<ext>.txt` ab, die allmydox indexiert. Architektur: [arc42](../../architecture/arc42/01-introduction.md), Entscheidungen: [ADRs](../../architecture/adr/).

## Systemvoraussetzungen
| | |
|---|---|
| Betriebssystem | Windows 10/11, Linux (getestet: Ubuntu 24.04) |
| Python | ≥ 3.9 (CI: 3.10 und 3.13) |
| OCR | Tesseract ≥ 4 mit Sprachdaten `deu` (und `eng`) |
| Ressourcen | ca. 200 MB RAM je OCR-Seite bei 300 dpi; kein GPU |

## Kapitelübersicht
| Kapitel | Wo |
|---|---|
| Installation, Updates, Deinstallation | [installation.md](installation.md) |
| Konfiguration (Optionen, Umgebungsvariablen) | [configuration.md](configuration.md) |
| Betrieb, Logging, Monitoring, Datensicherung, Wartung | [operations.md](operations.md) |
| Sicherheit | [security.md](security.md) |
| Fehlerbehebung | [troubleshooting.md](troubleshooting.md) |

## Nicht zutreffend
- **Deployment / Netzwerk / Ports:** lokales Desktop-Werkzeug, keine Server-Komponente, keine Netzwerkzugriffe zur Laufzeit.
- **Benutzerverwaltung:** keine eigenen Benutzer oder Rollen; es gelten die Dateirechte des Betriebssystems.
- **Datenhaltung:** keine eigene Datenbank; einzige Ausgabe sind die TXT-Dateien neben den Quellen.
