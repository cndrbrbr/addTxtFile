"""Shared fixtures: all test data is generated, no real documents in the repo (test-strategy)."""
import hashlib
import sqlite3
from pathlib import Path

import pytest

import ocr


def _has_tesseract() -> bool:
    try:
        ocr.check_tesseract()
        return True
    except ocr.OcrUnavailable:
        return False


HAS_TESSERACT = _has_tesseract()
needs_ocr = pytest.mark.skipif(not HAS_TESSERACT, reason="Tesseract nicht installiert")


_FONT_CANDIDATES = [
    "DejaVuSans.ttf",                                   # Linux (Pillow finds it in system font dirs)
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "arial.ttf",                                        # Windows
    "/System/Library/Fonts/Supplemental/Arial.ttf",     # macOS
]


def _font(size):
    """A TrueType font with umlauts; Pillow's built-in font has no ä/ö/ü glyphs."""
    from PIL import ImageFont
    for name in _FONT_CANDIDATES:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default(size=size)


def text_image(lines, size=(1400, 500)):
    from PIL import Image, ImageDraw, ImageFont
    img = Image.new("RGB", size, "white")
    draw = ImageDraw.Draw(img)
    font = _font(56)
    y = 40
    for line in lines:
        draw.text((40, y), line, fill="black", font=font)
        y += 90
    return img


def make_image(path: Path, lines) -> Path:
    text_image(lines).save(path)
    return path


def make_scanned_pdf(path: Path, pages) -> Path:
    """PDF whose pages are images only (no text layer). pages: list of line lists."""
    import io
    import pymupdf as fitz
    doc = fitz.open()
    for lines in pages:
        buf = io.BytesIO()
        text_image(lines, size=(1400, 600)).save(buf, format="PNG")
        page = doc.new_page(width=595, height=255)
        page.insert_image(page.rect, stream=buf.getvalue())
    doc.save(path)
    return path


def make_text_pdf(path: Path, texts) -> Path:
    import pymupdf as fitz
    doc = fitz.open()
    for t in texts:
        doc.new_page().insert_text((72, 72), t, fontsize=12)
    doc.save(path)
    return path


def make_mixed_pdf(path: Path, typed: str, scanned_lines) -> Path:
    import io
    import pymupdf as fitz
    doc = fitz.open()
    doc.new_page().insert_text((72, 72), typed, fontsize=12)
    buf = io.BytesIO()
    text_image(scanned_lines, size=(1400, 600)).save(buf, format="PNG")
    p = doc.new_page(width=595, height=255)
    p.insert_image(p.rect, stream=buf.getvalue())
    doc.save(path)
    return path


def make_sqlite(path: Path, rows=None) -> Path:
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE kunden (id INTEGER PRIMARY KEY, name TEXT, ort TEXT, umsatz REAL, logo BLOB)")
    conn.executemany("INSERT INTO kunden (name, ort, umsatz, logo) VALUES (?,?,?,?)", rows or [
        ("Müller GmbH", "Hamburg", 1200.5, b"\x89PNG"),
        ("Schmidt AG", "", 99.0, None),
    ])
    conn.execute("CREATE TABLE leer (id INTEGER)")
    conn.commit()
    conn.close()
    return path


def make_allmydox_db(path: Path) -> Path:
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE documents (fileID INTEGER PRIMARY KEY, filename TEXT)")
    conn.execute("CREATE TABLE nouns (nounID INTEGER PRIMARY KEY, noun TEXT)")
    conn.execute("INSERT INTO nouns (noun) VALUES ('Geheimindex')")
    conn.commit()
    conn.close()
    return path


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()
