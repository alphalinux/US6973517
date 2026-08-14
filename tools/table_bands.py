#!/usr/bin/env python3
"""Render a drawing sheet as trimmed, upright bands for transcription.

Table sheets have to be read off the scan, cell by cell; a whole-page render is
too small to tell 0501h from 050th. This pulls the sheet's bitmap, drops the
running header, rotates it upright using tex/sheets.json, trims the white
margins and slices what is left into overlapping bands.

Usage:
    tools/table_bands.py SHEET [BANDS]   -> build/bands/sheet-NNN-b.png
"""

import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from trace_figs import crop_ink, extract, strip_header  # noqa: E402

SHEETS = os.path.join(ROOT, "tex", "sheets.json")
OUT = os.path.join(ROOT, "build", "bands")
WORK = os.path.join(ROOT, "build", "sheets")

OVERLAP = 0.05  # fraction of a band repeated in the next, so no row is cut
BAND_WIDTH = 1700  # rendered width of each band, in pixels


def main():
    sheet = int(sys.argv[1])
    bands = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(WORK, exist_ok=True)

    info = json.load(open(SHEETS)).get(str(sheet), {})
    ink, png = extract(sheet)
    ink, _ = strip_header(ink)
    rotate = int(info.get("rotate", 0)) % 360
    if rotate:
        ink = np.rot90(ink, rotate // 90)
    ink = crop_ink(ink)
    os.remove(png)

    img = Image.fromarray(np.where(ink, 0, 255).astype(np.uint8))
    scale = BAND_WIDTH / img.width
    img = img.resize((BAND_WIDTH, max(1, int(img.height * scale))), Image.LANCZOS)

    h = img.height
    step = h / bands
    for i in range(bands):
        top = max(0, int(i * step - OVERLAP * step))
        bottom = min(h, int((i + 1) * step + OVERLAP * step))
        out = os.path.join(OUT, "sheet-%03d-%d.png" % (sheet, i + 1))
        img.crop((0, top, img.width, bottom)).save(out)
        print(out, (img.width, bottom - top))


if __name__ == "__main__":
    main()
