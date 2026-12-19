#!/usr/bin/env bash
# addTxtFile setup — Linux
# Usage:  bash setup.sh
# Installs the Python packages. Tesseract itself comes from the package manager:
#   sudo apt install tesseract-ocr tesseract-ocr-deu
set -euo pipefail
cd "$(dirname "$0")"

echo "=== addTxtFile setup (Linux) ==="

if ! python3 -m pip --version &>/dev/null; then
    echo "Installing pip..."
    TMP_PIP="$(mktemp)"
    curl -sSf https://bootstrap.pypa.io/get-pip.py -o "$TMP_PIP"
    python3 "$TMP_PIP" --user --break-system-packages
    rm "$TMP_PIP"
fi

echo "Installing Python dependencies..."
python3 -m pip install --break-system-packages -q -r requirements.txt

echo "Verifying installation..."
python3 - <<'PY'
import pymupdf, PIL, pytesseract
from PyQt6.QtCore import PYQT_VERSION_STR
import ocr
print(f"  pymupdf      {pymupdf.__version__}")
print(f"  Pillow       {PIL.__version__}")
print(f"  PyQt6        {PYQT_VERSION_STR}")
try:
    print(f"  Tesseract    {ocr.check_tesseract()}  Sprachen: {', '.join(ocr.available_languages())}")
except ocr.OcrUnavailable as exc:
    print(f"  Tesseract    FEHLT – {exc}")
    print("               sudo apt install tesseract-ocr tesseract-ocr-deu")
PY

echo ""
echo "Setup complete."
echo "Start the GUI:        bash start.sh"
echo "Command-line usage:   python3 main.py convert <directory>"
