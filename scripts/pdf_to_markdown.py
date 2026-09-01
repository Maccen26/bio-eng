"""Convert every PDF under course_material/pdf into Markdown.

Walks the PDF directory recursively and writes a matching ``.md`` file into
course_material/markdowns, preserving the exact subdirectory structure.

Usage:
    uv run python scripts/pdf_to_markdown.py
"""

from __future__ import annotations

from pathlib import Path

import pymupdf4llm

# course_material/ (this file lives in <root>/scripts/)
COURSE_MATERIAL = Path(__file__).resolve().parent.parent / "course_material"
PDF_DIR = COURSE_MATERIAL / "pdf"
MARKDOWN_DIR = COURSE_MATERIAL / "markdowns"


def convert_pdf(pdf_path: Path, out_path: Path) -> None:
    """Convert a single PDF to Markdown and write it to ``out_path``."""
    markdown = pymupdf4llm.to_markdown(str(pdf_path))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(markdown, encoding="utf-8")


def main() -> None:
    if not PDF_DIR.exists():
        raise SystemExit(f"PDF directory not found: {PDF_DIR}")

    pdf_files = sorted(PDF_DIR.rglob("*.pdf"))
    if not pdf_files:
        print(f"No PDFs found under {PDF_DIR}")
        return

    for pdf_path in pdf_files:
        # Mirror the subdirectory structure under markdowns/, swapping .pdf -> .md
        relative = pdf_path.relative_to(PDF_DIR).with_suffix(".md")
        out_path = MARKDOWN_DIR / relative

        print(f"Converting {relative} ...")
        try:
            convert_pdf(pdf_path, out_path)
        except Exception as exc:  # keep going even if one PDF fails
            print(f"  ! failed: {exc}")

    print(f"\nDone. Markdown written to {MARKDOWN_DIR}")


if __name__ == "__main__":
    main()
