#!/usr/bin/env python3
"""addTxtFile CLI: write <source>.txt next to images, scanned PDFs and SQLite DBs for allmydox."""
import argparse
import sys
from pathlib import Path

import runner
from converters import Options

__version__ = "0.2.0"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="addtxtfile", description=__doc__)
    p.add_argument("--version", action="version", version=f"addTxtFile {__version__}")
    sub = p.add_subparsers(dest="command", required=True)
    c = sub.add_parser("convert", help="Ordner rekursiv konvertieren")
    c.add_argument("directory")
    c.add_argument("--types", default="image,pdf,sqlite",
                   help="Kommagetrennt aus image,pdf,sqlite (Standard: alle)")
    c.add_argument("--lang", default="deu+eng", help="Tesseract-Sprachen (Standard: deu+eng)")
    c.add_argument("--force", action="store_true", help="Auch aktuelle TXT neu erzeugen")
    c.add_argument("--dry-run", action="store_true", help="Nur anzeigen, nichts schreiben")
    c.add_argument("--max-rows", type=int, default=100_000, help="Max. Zeilen je SQLite-Tabelle")
    c.add_argument("--pdf-min-chars", type=int, default=20,
                   help="PDF-Seiten mit weniger Textzeichen gelten als gescannt")
    c.add_argument("--no-skip-list", action="store_true",
                   help="Bilder/Scans ohne Text nicht merken, jedes Mal neu per OCR prüfen")
    c.add_argument("--include-qea", action="store_true", help="Auch Sparx-EA .qea/.qeax auslesen")
    c.add_argument("-q", "--quiet", action="store_true", help="Nur Fehler und Statistik ausgeben")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    types = {t.strip() for t in args.types.split(",") if t.strip()}
    unknown = types - {"image", "pdf", "sqlite"}
    if unknown:
        print(f"Unbekannte Typen: {', '.join(sorted(unknown))}", file=sys.stderr)
        return 2
    opts = Options(lang=args.lang, max_rows=args.max_rows, pdf_min_chars=args.pdf_min_chars,
                   include_qea=args.include_qea, types=types,
                   use_skip_list=not args.no_skip_list)
    root = Path(args.directory)
    if not root.is_dir():
        print(f"Fehler: '{root}' ist kein Ordner.", file=sys.stderr)
        return 2

    def log(r: runner.Result):
        if args.quiet and r.status not in (runner.FAILED, runner.NOTE):
            return
        try:
            rel = r.path.relative_to(root.resolve())
        except ValueError:
            rel = r.path
        line = f"  {r.status:<12} {rel}" + (f"  ({r.detail})" if r.detail else "")
        print(line, file=sys.stderr if r.status == runner.FAILED else sys.stdout)

    stats = runner.run(root, opts, force=args.force, dry_run=args.dry_run, log=log)
    print(f"Fertig: {stats.written} geschrieben, {stats.skipped} übersprungen, {stats.failed} Fehler.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
