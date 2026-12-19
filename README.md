# addTxtFile
extracts text from anything, databases, pictures

Teil der findthedocx-Suite: schreibt für **Bilder**, **gescannte PDFs** (OCR mit Tesseract) und **SQLite-Datenbanken** eine `.txt` neben die Quelle (`foto.jpg` → `foto.jpg.txt`), damit [allmydox](https://github.com/cndrbrbr/allmydox) sie indexieren und [findethedox](https://github.com/cndrbrbr/findethedox) sie anzeigen kann.

## Schnellstart
```bash
# Tesseract: Linux  sudo apt install tesseract-ocr tesseract-ocr-deu
#            Windows https://github.com/UB-Mannheim/tesseract/wiki (German auswählen)
bash setup.sh                     # Windows: setup.bat
bash start.sh                     # GUI;  Windows: start.bat
python3 main.py convert <ordner>  # CLI
```

## Dokumentation
- Benutzerhandbuch: [`doxs/manuals/user/`](doxs/manuals/user/README.md)
- Administratorhandbuch: [`doxs/manuals/administration/`](doxs/manuals/administration/README.md)
- Architektur (arc42) und ADRs: [`doxs/architecture/`](doxs/architecture/arc42/01-introduction.md)
- Tests: [`doxs/testing/`](doxs/testing/test-strategy.md)
