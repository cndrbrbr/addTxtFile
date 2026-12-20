# Installation, Update, Rollback, Deinstallation

## 1. Tesseract installieren
**Windows:** Installer von <https://github.com/UB-Mannheim/tesseract/wiki> ausführen, unter *Additional language data* **German** ankreuzen. Standardpfad `C:\Program Files\Tesseract-OCR` wird automatisch gefunden; anderer Pfad → Umgebungsvariable `TESSERACT_CMD` (siehe [configuration.md](configuration.md)).

**Linux (Debian/Ubuntu):**
```bash
sudo apt install tesseract-ocr tesseract-ocr-deu
```

## 2. addTxtFile installieren
```bash
git clone https://github.com/cndrbrbr/addTxtFile.git
cd addTxtFile
bash setup.sh        # Windows: setup.bat
```
`setup` installiert `requirements.txt` (pymupdf, Pillow, pytesseract, PyQt6) und prüft am Ende, ob Tesseract und welche Sprachen gefunden werden. Tesseract wird **nicht** automatisch installiert.

## 3. Prüfen
```bash
python3 main.py --version
python3 -m pip install -r requirements-dev.txt && python3 -m pytest -rs   # optional
```

## Update
```bash
git pull
bash setup.sh
```
Bereits erzeugte TXT bleiben gültig. Nach einem Update mit besserer OCR einmal `--force` laufen lassen, damit alle TXT neu entstehen.

## Rollback
`git checkout <vorheriger Tag/Commit>` und `setup` erneut ausführen. Die TXT-Dateien sind versionsunabhängig.

## Deinstallation
1. Ordner `addTxtFile` löschen.
2. Erzeugte TXT bei Bedarf entfernen (nur die von addTxtFile, erkennbar an der doppelten Endung), z. B. Linux:
   ```bash
   find /pfad -type f \( -name '*.png.txt' -o -name '*.jpg.txt' -o -name '*.jpeg.txt' -o -name '*.tif.txt' -o -name '*.tiff.txt' -o -name '*.bmp.txt' -o -name '*.gif.txt' -o -name '*.webp.txt' -o -name '*.pdf.txt' -o -name '*.db.txt' -o -name '*.sqlite.txt' -o -name '*.sqlite3.txt' \) -print
   ```
   (erst mit `-print` prüfen, dann `-delete`). Danach in allmydox neu indexieren.
   Die Merklisten entfernt `find /pfad -type f -name .addtxtfile-skip.json -delete` (Windows: `del /s /a:h \pfad\.addtxtfile-skip.json`).
3. Tesseract über die Systemverwaltung entfernen.
