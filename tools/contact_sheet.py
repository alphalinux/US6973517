#!/usr/bin/env python3
"""Render drawing sheets as contact sheets, for classifying them by eye.

Each drawing sheet has to be classified as a diagram (traced to vector) or a
table (transcribed into LaTeX), and landscape sheets have to be marked with the
rotation that brings them upright. That classification lives in
tex/sheets.json and is made by looking at the sheets, never at the OCR layer.

Usage:
    tools/contact_sheet.py FIRST LAST [PER_ROW]   -> build/contact-FIRST-LAST.png
"""

import os
import subprocess
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PDF = os.path.join(ROOT, "US6973517-searchable.pdf")
WORK = os.path.join(ROOT, "build", "contact")

TILE_W = 620  # wide enough to tell a table from a flowchart


def render(sheet):
    page = sheet + 1
    prefix = os.path.join(WORK, "s%03d" % sheet)
    out = prefix + "-%03d.png" % page
    if not os.path.exists(out):
        subprocess.run(
            ["pdftoppm", "-png", "-r", "72", "-f", str(page), "-l", str(page), PDF, prefix],
            check=True,
        )
    return Image.open(out).convert("L")


def main():
    first, last = int(sys.argv[1]), int(sys.argv[2])
    per_row = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    os.makedirs(WORK, exist_ok=True)

    tiles = []
    for sheet in range(first, last + 1):
        img = render(sheet)
        img = img.resize((TILE_W, int(img.height * TILE_W / img.width)), Image.LANCZOS)
        labeled = Image.new("L", (img.width, img.height + 26), 255)
        labeled.paste(img, (0, 26))
        ImageDraw.Draw(labeled).text((6, 6), "sheet %d (page %d)" % (sheet, sheet + 1), fill=0)
        ImageDraw.Draw(labeled).rectangle([0, 0, labeled.width - 1, labeled.height - 1], outline=0)
        tiles.append(labeled)

    rows = (len(tiles) + per_row - 1) // per_row
    w = max(t.width for t in tiles)
    h = max(t.height for t in tiles)
    sheet_img = Image.new("L", (w * per_row, h * rows), 255)
    for i, t in enumerate(tiles):
        sheet_img.paste(t, ((i % per_row) * w, (i // per_row) * h))

    out = os.path.join(ROOT, "build", "contact-%d-%d.png" % (first, last))
    sheet_img.save(out)
    print(out, sheet_img.size)


if __name__ == "__main__":
    main()
