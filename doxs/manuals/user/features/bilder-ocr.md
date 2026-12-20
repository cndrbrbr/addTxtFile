# Texterkennung in Bildern

1. **Name:** Bilder (OCR)
2. **Kurzbeschreibung:** erkennt gedruckten Text in PNG, JPG/JPEG, TIF/TIFF (auch mehrseitig), BMP, GIF und WEBP.
3. **Persona:** Anna (Whiteboard-Fotos, abfotografierte Dokumente).
4. **Nutzen:** Begriffe aus Bildern erscheinen in der Wortwolke und verknüpfen sich mit anderen Dokumenten.
5. **Use Case:** Anna fotografiert nach jedem Workshop das Whiteboard; in findethedox findet sie später alle Workshops zum Begriff „Budget“.
6. **Voraussetzungen:** Tesseract mit passender Sprache.
7. **Bedienung:** *Bilder (OCR)* ankreuzen, Start (bzw. `--types image`).
8. **Ergebnis:** `whiteboard.jpg.txt` neben `whiteboard.jpg`.
9. **Fehlerfälle/Einschränkungen:** Bilder ohne erkennbaren Text (< 3 Wörter) und Bilder unter 32 px erzeugen keine Datei; sie werden in `.addtxtfile-skip.json` gemerkt und erst nach einer Änderung wieder geprüft. Handschrift wird kaum erkannt. Bilder in Exportordnern von exportPowerpointSlides/manageSparxRepos werden übersprungen, weil deren Text dort schon als TXT liegt. In findethedox öffnet ein Klick die TXT, nicht das Bild – der Dateiname zeigt, zu welchem Bild sie gehört.
