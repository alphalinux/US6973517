#!/usr/bin/env python3
"""Verify the built PDF's text against the source text.

Both sides are clean electronic text (the reference is the USPTO full text from
Google Patents, the same source tools/gp2tex.py converts), so the description
and the claims should match word for word. The scanned PDF's OCR layer is not
used as a reference: it is wrong on precisely the tokens worth checking.

Usage:
    tools/check_text.py [built.pdf]
"""

import difflib
import html
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "raw", "US6973517B1-google-patents.html")
PDF = os.path.join(ROOT, "us6973517.pdf")

# Text that is in the document but not in the reference (front page, headings
# we add, the certificate) is skipped by anchoring on the description's first
# and the claims' last words.
START = "This patent application is related"
END = "without interrupting execution of said processors."

# The differences README.md explains under Verification; more is a regression.
EXPECTED_RUNS = 24


def reference():
    src = open(SRC, encoding="utf-8").read()
    parts = []
    for name in ("description", "claims"):
        m = re.search(r'<section itemprop="%s".*?</section>' % name, src, re.S)
        body = re.sub(r"<h2>.*?</h2>", "", m.group(0), flags=re.S)
        parts.append(html.unescape(re.sub(r"<[^>]+>", " ", body)))
    return " ".join(parts)


def built(path):
    out = subprocess.run(
        ["pdftotext", "-nopgbrk", path, "-"], check=True, capture_output=True, text=True
    ).stdout
    # Undo LaTeX's hyphenation at line breaks before comparing.
    out = re.sub(r"-\n(?=[a-z])", "", out)
    return out


def words(text):
    text = text.replace("’", "'").replace("‘", "'")
    text = text.replace("“", '"').replace("”", '"')
    text = text.replace("—", "--").replace("–", "-")
    # Our own running head, which is not part of the patent text.
    text = re.sub(r"US 6,973,517 B1\s*\d*", " ", text)
    text = re.sub(r"\s+", " ", text)
    # The two sides break tokens differently around punctuation and around
    # markup the reference flattens (V<sup>2</sup> -> "V 2", "I/O" -> "I/ O").
    text = re.sub(r"\s+([;:,.)\]}])", r"\1", text)
    text = re.sub(r"([(\[{/])\s+", r"\1", text)
    text = re.sub(r"(?<=[A-Za-z])\s+(?=\d)", "", text)
    text = re.sub(r"(?<=[\w)])\s*-\s*(?=[\w(])", "-", text)
    text = re.sub(r"(?<=\d),\s+(?=\d)", ",", text)  # 37, 002 vs 37,002
    text = re.sub(r"#\s+(?=\d)", "#", text)
    # We allow a line break after an underscore, so BB_WATCH can come back
    # from pdftotext as "BB_ WATCH".
    text = re.sub(r"_\s+", "_", text)
    # LaTeX hyphenates at line breaks, so hyphens cannot be compared reliably.
    text = text.replace("-", "")
    text = text.replace("\u2022", " ")  # itemize bullets, which we add
    return [w for w in re.split(r"\s+", text) if w]


def clip(seq, start, end):
    joined = " ".join(seq)
    i = joined.find(start)
    j = joined.rfind(end)
    if i < 0 or j < 0:
        raise SystemExit("could not anchor the comparison window")
    return joined[i : j + len(end)].split(" ")


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else PDF
    ref = clip(words(reference()), START, END)
    got = clip(words(built(path)), START, END)

    sm = difflib.SequenceMatcher(a=ref, b=got, autojunk=False)
    diffs = [op for op in sm.get_opcodes() if op[0] != "equal"]
    print("reference words: %d" % len(ref))
    print("document  words: %d" % len(got))
    print("similarity     : %.5f" % sm.ratio())
    print("difference runs: %d" % len(diffs))
    for tag, i1, i2, j1, j2 in diffs[:40]:
        print("\n%s @ ref[%d:%d] doc[%d:%d]" % (tag, i1, i2, j1, j2))
        print("  ref: %s" % " ".join(ref[max(0, i1 - 4) : i2 + 4]))
        print("  doc: %s" % " ".join(got[max(0, j1 - 4) : j2 + 4]))
    if len(diffs) > 40:
        print("\n... %d more" % (len(diffs) - 40))
    return 0 if len(diffs) <= EXPECTED_RUNS else 1


if __name__ == "__main__":
    sys.exit(main())
