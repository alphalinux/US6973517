#!/usr/bin/env python3
"""Trace the drawing sheets of US6973517-searchable.pdf into vector PDFs.

Each drawing sheet (source pages 2..125) is a 1-bit 400 dpi scan, which is the
ideal input for potrace. For each sheet we

  1. pull the embedded bitmap losslessly with pdfimages,
  2. drop the running header band ("U.S. Patent  Dec. 6, 2005  Sheet N of 124
     US 6,973,517 B1") by finding the first wide gap of blank rows below it,
  3. trim the surrounding white margins from the ink bounding box,
  4. potrace the result into figures/fig-NNN.pdf.

Sheet numbers here are drawing sheet numbers (1..124), i.e. source page N+1.

Usage:
    tools/trace_figs.py [first [last]]
"""

import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PDF = os.path.join(ROOT, "US6973517-searchable.pdf")
OUT = os.path.join(ROOT, "figures")
WORK = os.path.join(ROOT, "build", "sheets")

FIRST_SHEET, LAST_SHEET = 1, 124
DPI = 400
MARGIN_PX = 30  # white border to leave around the traced ink, in source pixels

# Hand-maintained classification of the 124 drawing sheets: figure label, kind
# (diagram or table) and the rotation, in degrees counterclockwise, needed to
# bring the drawing upright. Many sheets carry a landscape drawing printed
# sideways on a portrait page.
SHEETS = os.path.join(ROOT, "tex", "sheets.json")


def run(*cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)


def extract(sheet):
    """Return the sheet's scan as a boolean ink array (True == black)."""
    page = sheet + 1
    prefix = os.path.join(WORK, "p%03d" % sheet)
    run("pdfimages", "-png", "-f", str(page), "-l", str(page), PDF, prefix)
    candidates = sorted(
        f for f in os.listdir(WORK) if f.startswith("p%03d-" % sheet) and f.endswith(".png")
    )
    if len(candidates) != 1:
        raise SystemExit("sheet %d: expected 1 image, got %r" % (sheet, candidates))
    path = os.path.join(WORK, candidates[0])
    img = Image.open(path).convert("L")
    return np.asarray(img) < 128, path


def strip_header(ink):
    """Remove the running header band at the top of a drawing sheet.

    The header ("U.S. Patent  Dec. 6, 2005  Sheet N of 124  US 6,973,517 B1")
    is a shallow band of ink near the top, separated from the drawing by a tall
    run of blank rows. Find the first band of ink that starts in the top 15%
    of the page and is no more than 4% of the page tall, and cut below it.
    """
    rows = ink.any(axis=1)
    h = len(rows)
    top_limit = int(0.15 * h)
    max_band = int(0.04 * h)
    min_gap = int(0.015 * h)

    ink_rows = np.flatnonzero(rows)
    if not len(ink_rows) or ink_rows[0] > top_limit:
        return ink, 0

    # Extent of the first contiguous-ish band of ink.
    y = ink_rows[0]
    end = y
    gap = 0
    while y < h:
        if rows[y]:
            end = y
            gap = 0
        else:
            gap += 1
            if gap >= min_gap:
                break
        y += 1
    if end - ink_rows[0] > max_band:
        return ink, 0  # not a header band; leave the sheet alone
    cut = min(h, end + 1)
    return ink[cut:], cut


def crop_ink(ink):
    rows = np.flatnonzero(ink.any(axis=1))
    cols = np.flatnonzero(ink.any(axis=0))
    if not len(rows) or not len(cols):
        raise SystemExit("blank sheet")
    y0 = max(0, rows[0] - MARGIN_PX)
    y1 = min(ink.shape[0], rows[-1] + 1 + MARGIN_PX)
    x0 = max(0, cols[0] - MARGIN_PX)
    x1 = min(ink.shape[1], cols[-1] + 1 + MARGIN_PX)
    return ink[y0:y1, x0:x1]


def trace(sheet, ink):
    pbm = os.path.join(WORK, "fig-%03d.pbm" % sheet)
    pdf = os.path.join(OUT, "fig-%03d.pdf" % sheet)
    Image.fromarray(np.where(ink, 0, 255).astype(np.uint8)).convert("1").save(pbm)
    run("potrace", "-b", "pdf", "-r", str(DPI), "-o", pdf, pbm)
    os.remove(pbm)
    return pdf


def main():
    first = int(sys.argv[1]) if len(sys.argv) > 1 else FIRST_SHEET
    last = int(sys.argv[2]) if len(sys.argv) > 2 else LAST_SHEET
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(WORK, exist_ok=True)

    manifest = {}
    mpath = os.path.join(OUT, "manifest.json")
    if os.path.exists(mpath):
        manifest = json.load(open(mpath))
    sheets = json.load(open(SHEETS)) if os.path.exists(SHEETS) else {}

    for sheet in range(first, last + 1):
        info = sheets.get(str(sheet), {})
        kind = info.get("kind", "diagram")
        if kind != "diagram":
            print("sheet %3d -> %s, written in LaTeX by hand; not traced"
                  % (sheet, kind))
            continue
        ink, png = extract(sheet)
        stripped, cut = strip_header(ink)
        rotate = int(info.get("rotate", 0)) % 360
        if rotate:
            stripped = np.rot90(stripped, rotate // 90)
        cropped = crop_ink(stripped)
        pdf = trace(sheet, cropped)
        os.remove(png)
        manifest[str(sheet)] = {
            "page": sheet + 1,
            "file": os.path.relpath(pdf, ROOT),
            "header_cut_px": int(cut),
            "rotate": rotate,
            "size_px": [int(cropped.shape[1]), int(cropped.shape[0])],
        }
        print(
            "sheet %3d -> %s  (%dx%d px, header cut at y=%d)"
            % (sheet, os.path.basename(pdf), cropped.shape[1], cropped.shape[0], cut)
        )

    with open(mpath, "w") as f:
        json.dump(manifest, f, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
