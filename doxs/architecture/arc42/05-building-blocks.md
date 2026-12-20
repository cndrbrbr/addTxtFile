# 5. Bausteinsicht (Stand v0.2.0)

```mermaid
classDiagram
    class main { CLI: convert DIR [--force] [--types] [--lang] [--dry-run] }
    class gui { PyQt6-Fenster: Ordner, Optionen, Log, Fortschritt }
    class runner { walk(dir) ; plan() ; run() ; Statistik }
    class Converter { <<interface>> extensions ; can_convert(path) ; convert(path) str }
    class ImageConverter
    class ScannedPdfConverter
    class SqliteConverter
    class ocr { ocr_image(PIL.Image, lang) str ; check_tesseract() }
    class skiplist { SkipList(folder, lang, min_words) ; lookup(path) ; record(path, reason) ; forget(path) ; save() }
    runner --> skiplist
    class output { target_path(src) ; is_up_to_date(src) ; write_atomic(path, text) }
    main --> runner
    gui --> runner
    runner --> Converter
    runner --> output
    Converter <|.. ImageConverter
    Converter <|.. ScannedPdfConverter
    Converter <|.. SqliteConverter
    ImageConverter --> ocr
    ScannedPdfConverter --> ocr
```

| Datei | Verantwortung |
|---|---|
| `main.py` | Kommandozeile, ruft `runner` |
| `gui.py` | PyQt6-Oberfläche, Lauf in Worker-Thread |
| `runner.py` | Ordner durchlaufen, Konverter wählen, Ausschlüsse (Kap. 8.3), Zähler (neu/übersprungen/Fehler) |
| `converters/image.py` | Bild laden (Pillow), OCR; mehrseitige TIFFs je Seite, `\f`-getrennt |
| `converters/pdf_scan.py` | Textebene prüfen, gescannte Seiten mit 300 dpi rendern, OCR |
| `converters/sqlite_db.py` | Tabellen + Textwerte auslesen; *Umsetzung:* SQLite wird an der Dateisignatur erkannt (`Thumbs.db` u. ä. → übersprungen) |
| `converters/__init__.py` | `Options` (alle Schwellwerte), `Skip` (Datei braucht keine TXT), Registry `all_converters()` |
| `ocr.py` | dünne Hülle um pytesseract, Tesseract-Pfad unter Windows finden |
| `skiplist.py` (ADR-006) | Merkdatei je Ordner laden, prüfen, aktualisieren, atomar schreiben |
| `output.py` | Zielpfad, Aktualitätsprüfung, atomares Schreiben (tmp + rename) |
