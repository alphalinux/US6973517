#!/usr/bin/env python3
r"""Convert the Google Patents HTML for US 6,973,517 B1 into LaTeX source.

The scanned PDF's OCR text layer is not used anywhere: it mangles exactly the
content that matters (hex constants, register names). Google Patents serves the
USPTO electronic full text, which is what we convert here.

Outputs:
    tex/abstract.tex  the abstract
    tex/spec.tex      description, as \section*'d paragraphs
    tex/claims.tex    the 10 claims
"""

import html
import os
import re
import sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "raw", "US6973517B1-google-patents.html")

# Certificate of Correction, issued July 14, 2009. Applied inline here; the
# certificate itself is reproduced in tex/certificate.tex.
CORRECTIONS = [
    ("usename", "username"),
    ("there is only A1 MBM", "there is only 1 MBM"),
    ("PowerOnSelfrest", "PowerOnSelfTest"),
    ("FRU callout 19,014", "FRU callout 19,044"),
]
CLAIM_CORRECTIONS = [
    ("plurality of microprocessor associated", "plurality of microprocessors associated"),
]

UNICODE = {
    "\u201c": "``",
    "\u201d": "''",
    "\u2018": "`",
    "\u2019": "'",
    "\u2014": "---",
    "\u2013": "--",
    "\u2212": "$-$",
    "\u00d7": "$\\times$",
    "\u2260": "$\\neq$",
    "\u00bd": "\\textonehalf{}",
    "\u00ae": "\\textsuperscript{\\textregistered}",
    "\u00b0": "$^{\\circ}$",
    "\u00a0": " ",
}

ESCAPES = {
    "\\": "\\textbackslash{}",
    "{": "\\{",
    "}": "\\}",
    "&": "\\&",
    "%": "\\%",
    "$": "\\$",
    "#": "\\#",
    "_": "\\_",
    "~": "\\textasciitilde{}",
    "^": "\\textasciicircum{}",
    # T1 fonts turn << and >> into guillemets, which mangles the SRM prompt.
    "<": "\\textless{}",
    ">": "\\textgreater{}",
}


def escape(text):
    out = []
    for ch in text:
        if ch in ESCAPES:
            out.append(ESCAPES[ch])
        elif ch in UNICODE:
            out.append(UNICODE[ch])
        elif ord(ch) > 126:
            raise SystemExit("unhandled character %r (U+%04X)" % (ch, ord(ch)))
        else:
            out.append(ch)
    return "".join(out)


def figref(text):
    r"""Turn one <figref> into cross references.

    Simple references ("FIG. 1") become one link. Compound ones are linked
    piece by piece, so that every figure named in "FIGS. 21A and B",
    "FIG. 46B-D" or "FIGS. 88-110" is reachable:

        FIGS. 21A and B  ->  FIGS.~\figlink{21A}{21A} and \figlink{21B}{B}

    A bare letter takes the number of the figure before it, which is how the
    patent writes the second half of a split figure.
    """
    text = re.sub(r"\s+", " ", text).strip()
    m = re.fullmatch(r"FIG\. (\d+)", text)
    if m:
        return "\\figref{%s}" % m.group(1)

    out = []
    pos = 0
    prefix = ""
    for m in re.finditer(r"\d+[A-Z]?|(?<![A-Za-z])[A-Z](?![A-Za-z])", text):
        out.append(escape(text[pos : m.start()]))
        token = m.group(0)
        n = re.match(r"(\d+)", token)
        if n:
            prefix = n.group(1)
            label = token
        else:
            label = prefix + token  # the B of "21A and B"
        out.append("\\figlink{%s}{%s}" % (label, escape(token)))
        pos = m.end()
    out.append(escape(text[pos:]))
    joined = "".join(out)
    return joined.replace("FIG. ", "FIG.~").replace("FIGS. ", "FIGS.~")


def has_toplevel_item(text):
    """True if text has an \\item outside of any nested itemize."""
    depth = 0
    for line in text.split("\n"):
        stripped = line.lstrip()
        if stripped.startswith("\\item") and depth == 0:
            return True
        depth += line.count("\\begin{itemize}") - line.count("\\end{itemize}")
    return False


def as_numbered_list(body):
    """If top-level items are consecutively numbered, return (start, items).

    The patent office markup renders numbered lists as plain bullets with the
    number kept in the text, which would print as a bullet and a number both.
    """
    items, depth, current = [], 0, None
    for line in body.split("\n"):
        opens = line.count("\\begin{itemize}") - line.count("\\end{itemize}")
        if depth == 0 and line.lstrip().startswith("\\item"):
            if current is not None:
                items.append(current)
            current = [line]
        elif current is not None:
            current.append(line)
        else:
            return None  # content outside of any item
        depth += opens
    if current is not None:
        items.append(current)
    if not items:
        return None

    first = re.match(r"^\\item\s+(\d+)\.\s", items[0][0])
    if not first:
        return None
    start = int(first.group(1))
    stripped = []
    for offset, item in enumerate(items):
        m = re.match(r"^\\item\s+%d\.\s+(.*)$" % (start + offset), item[0])
        if not m:
            break
        stripped.append("\n".join(["\\item " + m.group(1)] + item[1:]))
    # Anything past the numbered run stays an ordinary bulleted list.
    rest = ["\n".join(item) for item in items[len(stripped) :]]
    return start, stripped, rest


def is_single_list(text):
    """True if text is exactly one itemize environment and nothing else."""
    if not text.startswith("\\begin{itemize}") or not text.endswith("\\end{itemize}"):
        return False
    tokens = re.findall(r"\\(?:begin|end)\{itemize\}", text)
    depth = 0
    for i, token in enumerate(tokens):
        depth += 1 if token.startswith("\\begin") else -1
        # Reaching depth 0 before the last token means two sibling lists.
        if depth == 0 and i != len(tokens) - 1:
            return False
    return depth == 0


class Converter(HTMLParser):
    """Turn the patent-office markup inside a <section> into LaTeX."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.saved = []
        self.buf = []
        self.stack = []
        self.list_depth = 0
        self.in_figref = False

    # -- helpers ---------------------------------------------------------
    def emit(self, s):
        self.out.append(s)

    def push(self):
        """Start collecting output into a fresh buffer (used for <li>)."""
        self.saved.append(self.out)
        self.out = []

    def pop(self):
        text = "\n".join(self.out).strip()
        self.out = self.saved.pop()
        return text

    def flush(self, wrap=None):
        text = re.sub(r"[ \t\n]+", " ", "".join(self.buf)).strip()
        self.buf = []
        if not text:
            return
        if wrap:
            text = wrap % text
        self.emit(text)
        self.emit("")

    # -- parser callbacks ------------------------------------------------
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get("class", "")
        if tag == "heading":
            self.flush()
            self.stack.append("heading")
        elif tag == "div" and "description-paragraph" in cls:
            self.flush()
        elif tag == "div" and "claim-text" in cls:
            self.flush()
        elif tag == "figref":
            self.in_figref = True
            self.figbuf = []
        elif tag == "b":
            self.buf.append("\\textbf{")
        elif tag == "i":
            self.buf.append("\\textit{")
        elif tag == "sup":
            self.buf.append("\\textsuperscript{")
        elif tag == "sub":
            self.buf.append("\\textsubscript{")
        elif tag == "br":
            self.buf.append("\\\\\n")
        elif tag == "ul":
            self.flush()
            self.list_depth += 1
            self.push()
        elif tag == "li":
            self.flush()
            self.push()

    def handle_endtag(self, tag):
        if tag == "heading":
            self.stack.pop()
            self.flush(wrap="\\section*{%s}")
        elif tag in ("b", "i", "sup", "sub"):
            self.buf.append("}")
        elif tag == "figref":
            self.in_figref = False
            self.buf.append(figref("".join(self.figbuf)))
        elif tag == "li":
            self.flush()
            text = self.pop()
            if not text:
                return
            # An <li> whose whole content is a nested <ul> is just a wrapper.
            # Passing it through as an \item would add a level of nesting for
            # nothing, and LaTeX only allows four.
            if is_single_list(text):
                self.emit(text)
            else:
                self.emit("\\item %s" % text)
        elif tag == "ul":
            self.flush()
            self.list_depth -= 1
            body = self.pop()
            if not body:
                return
            if has_toplevel_item(body):
                numbered = as_numbered_list(body)
                if numbered and numbered[1]:
                    start, entries, rest = numbered
                    self.emit("\\begin{enumerate}[start=%d]" % start)
                    self.emit("\n".join(entries))
                    self.emit("\\end{enumerate}")
                    if rest:
                        self.emit("\\begin{itemize}")
                        self.emit("\n".join(rest))
                        self.emit("\\end{itemize}")
                    self.emit("")
                    return
                # A list must open with an \item, never with a nested list.
                if body.startswith("\\begin{itemize}"):
                    body = "\\item\n" + body
                self.emit("\\begin{itemize}")
                self.emit(body)
                self.emit("\\end{itemize}")
            else:
                self.emit(body)
            self.emit("")
        elif tag == "div":
            self.flush()

    def handle_data(self, data):
        if self.in_figref:
            self.figbuf.append(data)
        else:
            self.buf.append(escape(data))

    def result(self):
        self.flush()
        text = "\n".join(self.out)
        text = re.sub(r"\n{3,}", "\n\n", text)
        # An itemize whose items all got swallowed would break the build.
        text = re.sub(r"\\begin\{itemize\}\s*\\end\{itemize\}\n?", "", text)
        # Trailing space inside a superscript group, as in V<sup>2 </sup>PWM.
        text = re.sub(r"(\\textsuperscript\{[^{}]*?) +\}", r"\1}", text)
        return text.strip() + "\n"


def section(src, name):
    m = re.search(r'<section itemprop="%s".*?</section>' % name, src, re.S)
    if not m:
        raise SystemExit("no %s section in %s" % (name, SRC))
    body = m.group(0)
    # Drop Google's own chrome (the <h2>Description</h2> heading etc).
    body = re.sub(r"<h2>.*?</h2>", "", body, flags=re.S)
    return body


def convert(body):
    c = Converter()
    c.feed(body)
    return c.result()


def apply_corrections(text, table):
    for wrong, right in table:
        n = text.count(wrong)
        if n != 1:
            print("warning: correction target %r found %d times" % (wrong, n),
                  file=sys.stderr)
        text = text.replace(wrong, right)
    return text


def claims_to_tex(text):
    """Split the flat claim stream into an enumerate of claims."""
    lines = text.split("\n")
    out = ["\\begin{enumerate}[leftmargin=*,label=\\arabic*.,ref=\\arabic*]"]
    started = False
    for line in lines:
        stripped = line.strip()
        if not stripped:
            if started:
                out.append("")
            continue
        m = re.match(r"^(\d+)\.\s+(.*)$", stripped)
        if m and int(m.group(1)) == len(
            [l for l in out if l.startswith("\\item")]
        ) + 1:
            out.append("\\item %s" % m.group(2))
            started = True
        else:
            out.append(stripped)
    out.append("\\end{enumerate}")
    return "\n".join(out) + "\n"


def abstract_to_tex(src):
    m = re.search(r'<abstract[^>]*>(.*?)</abstract>', src, re.S)
    if not m:
        m = re.search(r'itemprop="abstract"[^>]*>(.*?)</(?:div|section)>', src, re.S)
    if not m:
        raise SystemExit("no abstract found")
    return convert(re.sub(r"<h2>.*?</h2>", "", m.group(1), flags=re.S))


def main():
    src = open(SRC, encoding="utf-8").read()

    abstract = abstract_to_tex(src)
    spec = convert(section(src, "description"))
    spec = apply_corrections(spec, CORRECTIONS)

    claims = convert(section(src, "claims"))
    claims = apply_corrections(claims, CLAIM_CORRECTIONS)
    claims = claims_to_tex(claims)

    header = (
        "%% Generated by tools/gp2tex.py from raw/US6973517B1-google-patents.html\n"
        "%% Do not edit by hand.\n"
    )
    for path, text in (
        (os.path.join(ROOT, "tex", "abstract.tex"), abstract),
        (os.path.join(ROOT, "tex", "spec.tex"), spec),
        (os.path.join(ROOT, "tex", "claims.tex"), claims),
    ):
        with open(path, "w", encoding="utf-8") as f:
            f.write(header + text)
        print("wrote %s (%d bytes)" % (path, len(text)))


if __name__ == "__main__":
    main()
