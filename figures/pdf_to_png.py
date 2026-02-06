#!/usr/bin/env python3
"""Convert PDF figures to PNG for clean embedding in the blog (no PDF viewer UI)."""
from pathlib import Path
import fitz  # PyMuPDF

FIGURES_DIR = Path(__file__).resolve().parent
DPI = 150  # Resolution for crisp display (2x for retina if desired, use 200+)

def main():
    for pdf_path in sorted(FIGURES_DIR.glob("*.pdf")):
        png_path = pdf_path.with_suffix(".png")
        if png_path.exists() and png_path.stat().st_mtime >= pdf_path.stat().st_mtime:
            print(f"Skip (up to date): {pdf_path.name}")
            continue
        try:
            doc = fitz.open(pdf_path)
            page = doc[0]
            # zoom = DPI/72 for resolution
            mat = fitz.Matrix(DPI / 72, DPI / 72)
            pix = page.get_pixmap(matrix=mat, alpha=False)
            pix.save(str(png_path))
            doc.close()
            print(f"Converted: {pdf_path.name} -> {png_path.name}")
        except Exception as e:
            print(f"Error {pdf_path.name}: {e}")

if __name__ == "__main__":
    main()
