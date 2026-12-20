"""Converter registry (arc42 5). Each converter: name, extensions, skip_reason(), convert()."""
from dataclasses import dataclass, field


@dataclass
class Options:
    lang: str = "deu+eng"          # Tesseract languages (ADR-002)
    min_words: int = 3             # OCR results below this are discarded (arc42 8.4)
    pdf_min_chars: int = 20        # page text-layer threshold (ADR-003)
    pdf_dpi: int = 300
    max_rows: int = 100_000        # per SQLite table (arc42 8.4)
    min_image_px: int = 32
    use_skip_list: bool = True     # remember textless OCR sources (ADR-006)
    include_qea: bool = False      # Sparx EA files are SQLite too (arc42 8.3)
    types: set = field(default_factory=lambda: {"image", "pdf", "sqlite"})


class Skip(Exception):
    """Raised by convert() when a file turns out not to need a TXT (reason in args[0])."""


def all_converters():
    from .image import ImageConverter
    from .pdf_scan import ScannedPdfConverter
    from .sqlite_db import SqliteConverter
    return [ImageConverter(), ScannedPdfConverter(), SqliteConverter()]
