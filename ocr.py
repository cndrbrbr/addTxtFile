"""Thin wrapper around pytesseract (ADR-002)."""
from __future__ import annotations

import os
import shutil
from pathlib import Path

_WINDOWS_CANDIDATES = [
    Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Tesseract-OCR" / "tesseract.exe",
    Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")) / "Tesseract-OCR" / "tesseract.exe",
    Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "Tesseract-OCR" / "tesseract.exe",
]


class OcrUnavailable(RuntimeError):
    pass


def find_tesseract() -> str | None:
    """Return the tesseract executable: $TESSERACT_CMD, PATH, then the usual Windows folders."""
    env = os.environ.get("TESSERACT_CMD")
    if env and Path(env).is_file():
        return env
    found = shutil.which("tesseract")
    if found:
        return found
    if os.name == "nt":
        for cand in _WINDOWS_CANDIDATES:
            if cand.is_file():
                return str(cand)
    return None


_checked: dict[str, object] = {}


def check_tesseract() -> str:
    """Configure pytesseract and return the Tesseract version. Raises OcrUnavailable."""
    if "version" in _checked:
        return _checked["version"]  # type: ignore[return-value]
    try:
        import pytesseract
    except ImportError as exc:
        raise OcrUnavailable("Python-Paket 'pytesseract' fehlt (pip install pytesseract)") from exc
    cmd = find_tesseract()
    if not cmd:
        raise OcrUnavailable(
            "Tesseract nicht gefunden. Installation siehe doxs/manuals/administration/installation.md "
            "oder Umgebungsvariable TESSERACT_CMD setzen.")
    pytesseract.pytesseract.tesseract_cmd = cmd
    version = str(pytesseract.get_tesseract_version())
    _checked["version"] = version
    return version


def available_languages() -> list[str]:
    check_tesseract()
    import pytesseract
    return pytesseract.get_languages(config="")


def ocr_image(image, lang: str = "deu+eng") -> str:
    """Run OCR on a PIL image and return the recognised text."""
    check_tesseract()
    import pytesseract
    if image.mode not in ("RGB", "L"):
        image = image.convert("RGB")
    return pytesseract.image_to_string(image, lang=lang)


def word_count(text: str) -> int:
    return sum(1 for w in text.split() if any(ch.isalnum() for ch in w))
