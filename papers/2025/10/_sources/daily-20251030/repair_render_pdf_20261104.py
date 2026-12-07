"""Render only the safeguard report tables used in this supplement."""
from pathlib import Path
import pdfplumber

root = Path(__file__).resolve().parent
with pdfplumber.open(root / "repair-safeguard-pdf.raw") as pdf:
    for page in (3, 7):
        pdf.pages[page].to_image(resolution=110).save(root / f"repair-safeguard-page-{page + 1}.png")
