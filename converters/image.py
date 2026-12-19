"""Images -> OCR text."""
from pathlib import Path

import ocr
from . import Options, Skip


class ImageConverter:
    name = "image"
    extensions = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp", ".gif", ".webp"}
    needs_ocr = True

    def convert(self, path: Path, opts: Options) -> str:
        from PIL import Image, ImageSequence
        with Image.open(path) as img:
            if img.width < opts.min_image_px or img.height < opts.min_image_px:
                raise Skip(f"Bild kleiner als {opts.min_image_px}px")
            # multi-page TIFF: one block per frame, separated by form feed like PDFs
            frames = [f.copy() for f in ImageSequence.Iterator(img)] if path.suffix.lower() in (".tif", ".tiff") else [img.copy()]
        parts = [ocr.ocr_image(f, opts.lang).strip() for f in frames]
        text = "\n\n\f".join(p for p in parts if p)
        if ocr.word_count(text) < opts.min_words:
            raise Skip(f"zu wenig Text erkannt (< {opts.min_words} Wörter)")
        return text + "\n"
