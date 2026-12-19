"""ADR-003: only pages without a text layer are OCR'd."""
import pytest

from converters import Options, Skip
from converters.pdf_scan import ScannedPdfConverter
from tests.conftest import make_mixed_pdf, make_scanned_pdf, make_text_pdf, needs_ocr


def test_text_pdf_is_skipped(tmp_path):
    pdf = make_text_pdf(tmp_path / "text.pdf", ["Dies ist ein getippter Vertrag mit Textebene."])
    with pytest.raises(Skip, match="Textebene"):
        ScannedPdfConverter().convert(pdf, Options())


def test_scanned_page_detection(tmp_path):
    import pymupdf as fitz
    pdf = make_mixed_pdf(tmp_path / "m.pdf", "Anschreiben mit genug Text auf der Seite", ["Anlage"])
    with fitz.open(pdf) as doc:
        assert ScannedPdfConverter.scanned_pages(doc, 20) == [1]


@needs_ocr
def test_scanned_pdf_ocr_with_page_separator(tmp_path):
    pdf = make_scanned_pdf(tmp_path / "scan.pdf", [["Rechnung Nummer 4711", "Firma Beispiel"],
                                                   ["Lieferschein Hamburg", "Seite zwei"]])
    text = ScannedPdfConverter().convert(pdf, Options())
    assert "Rechnung" in text and "Lieferschein" in text
    assert "\f" in text
    assert text.index("Rechnung") < text.index("Lieferschein")


@needs_ocr
def test_mixed_pdf_only_scanned_text(tmp_path):
    pdf = make_mixed_pdf(tmp_path / "m.pdf", "Getipptes Anschreiben Vertrag", ["Gescannte Anlage Zeugnis"])
    text = ScannedPdfConverter().convert(pdf, Options())
    assert "Zeugnis" in text
    assert "Anschreiben" not in text


def test_encrypted_pdf_raises(tmp_path):
    import pymupdf as fitz
    p = tmp_path / "geheim.pdf"
    doc = fitz.open()
    doc.new_page()
    doc.save(p, encryption=fitz.PDF_ENCRYPT_AES_256, user_pw="x", owner_pw="y")
    with pytest.raises(RuntimeError, match="passwort"):
        ScannedPdfConverter().convert(p, Options())
