@echo off
REM addTxtFile setup — Windows
REM Installs the Python packages. Tesseract itself needs its own installer:
REM   https://github.com/UB-Mannheim/tesseract/wiki  (choose "German" under language data)

setlocal
cd /d "%~dp0"

echo === addTxtFile setup (Windows) ===

echo Installing Python dependencies...
python -m pip install --upgrade pip --quiet
python -m pip install --quiet -r requirements.txt

echo Verifying installation...
python -c "import pymupdf, PIL; from PyQt6.QtCore import PYQT_VERSION_STR; import ocr; print('  pymupdf     ', pymupdf.__version__); print('  Pillow      ', PIL.__version__); print('  PyQt6       ', PYQT_VERSION_STR)"
python -c "import ocr; print('  Tesseract   ', ocr.check_tesseract(), ' Sprachen:', ', '.join(ocr.available_languages()))" || echo   Tesseract FEHLT - Installer: https://github.com/UB-Mannheim/tesseract/wiki

echo.
echo Setup complete.
echo Start the GUI:        start.bat
echo Command-line usage:   python main.py convert ^<directory^>

endlocal
