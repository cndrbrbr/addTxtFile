"""Scanned PDF pages -> OCR text (ADR-003). Pages that already have a text layer are left to allmydox."""
from pathlib import Path

import ocr
from . import Options, Skip


class ScannedPdfConverter:
    name = "pdf"
    extensions = {".pdf"}
    needs_ocr = True

    @staticmethod
    def scanned_pages(doc, min_chars: int) -> list[int]:
        return [i for i, page in enumerate(doc) if len(page.get_text().strip()) < min_chars]

    def convert(self, path: Path, opts: Options) -> str:
        import pymupdf as fitz
        from PIL import Image
        with fitz.open(path) as doc:
            if doc.needs_pass:
                raise RuntimeError("PDF ist passwortgeschützt")
            pages = self.scanned_pages(doc, opts.pdf_min_chars)
            if not pages:
                raise Skip("PDF hat Textebene (liest allmydox direkt)")
            parts = []
            for i in pages:
                pix = doc[i].get_pixmap(dpi=opts.pdf_dpi, colorspace=fitz.csGRAY, alpha=False)
                img = Image.frombytes("L", (pix.width, pix.height), pix.samples)
                text = ocr.ocr_image(img, opts.lang).strip()
                if text:
                    parts.append(text)
        text = "\n\n\f".join(parts)
        if ocr.word_count(text) < opts.min_words:
            raise Skip(f"zu wenig Text erkannt (< {opts.min_words} Wörter)")
        return text + "\n"
