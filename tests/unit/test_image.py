"""Images -> OCR (arc42 1.1, 8.4)."""
import pytest
from PIL import Image

from converters import Options, Skip
from converters.image import ImageConverter
from tests.conftest import make_image, needs_ocr


@needs_ocr
def test_text_is_recognised(tmp_path):
    img = make_image(tmp_path / "rechnung.png", ["Rechnung Müller", "Betrag fällig am Montag"])
    text = ImageConverter().convert(img, Options())
    assert "Rechnung" in text
    assert "Müller" in text


@needs_ocr
def test_jpeg_supported(tmp_path):
    p = tmp_path / "x.jpg"
    from tests.conftest import text_image
    text_image(["Protokoll der Sitzung"]).save(p, quality=90)
    assert "Protokoll" in ImageConverter().convert(p, Options())


@needs_ocr
def test_blank_image_yields_skip(tmp_path):
    p = tmp_path / "leer.png"
    Image.new("RGB", (400, 300), "white").save(p)
    with pytest.raises(Skip, match="zu wenig Text"):
        ImageConverter().convert(p, Options())


def test_tiny_image_skipped_without_ocr(tmp_path):
    p = tmp_path / "icon.png"
    Image.new("RGB", (16, 16), "white").save(p)
    with pytest.raises(Skip, match="kleiner"):
        ImageConverter().convert(p, Options())


def test_corrupt_image_raises(tmp_path):
    p = tmp_path / "kaputt.png"
    p.write_bytes(b"not a png")
    with pytest.raises(Exception):
        ImageConverter().convert(p, Options())
