"""Target path, freshness check and atomic writing of the generated TXT (ADR-001, arc42 8.1/8.2)."""
import os
from pathlib import Path


def target_path(src: Path) -> Path:
    """foto.jpg -> foto.jpg.txt in the same folder."""
    return src.with_name(src.name + ".txt")


def is_up_to_date(src: Path) -> bool:
    tgt = target_path(src)
    try:
        return tgt.stat().st_mtime >= src.stat().st_mtime
    except FileNotFoundError:
        return False


def write_atomic(path: Path, text: str) -> None:
    """Write UTF-8 text via a temp file + os.replace so readers never see half a file."""
    tmp = path.with_name(path.name + ".tmp")
    try:
        with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        os.replace(tmp, path)
    finally:
        if tmp.exists():
            tmp.unlink()
