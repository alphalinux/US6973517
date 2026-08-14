# US 6,973,517 B1 as a text-based PDF

`US6973517-searchable.pdf` is a 156-page scan of US Patent 6,973,517 B1
("Partition formation using microprocessors in a multiprocessor computer
system") with an OCR text layer that cannot be trusted: it reads `0501h` as
`050th` and `0505h` as `Q50oh`. This tree rebuilds the patent as a real
text-based PDF.

    make            build us6973517.pdf
    make text       regenerate tex/{abstract,spec,claims}.tex from raw/
    make figures    trace every diagram sheet into figures/
    make drawings   regenerate tex/drawings.tex from tex/sheets.json
    make check      diff the built PDF's text against the source text

## Where the content comes from

| Part | Source |
| --- | --- |
| Description, claims, abstract | USPTO electronic full text, via Google Patents (`raw/`), converted by `tools/gp2tex.py` |
| Front page | Page 1 of the scan; patent numbers, dates and the citation list cross-checked against the Google Patents structured data |
| 75 diagram sheets | potrace vectorizations of the 400 dpi bitonal scans (`tools/trace_figs.py`) |
| 49 table sheets | transcribed by hand from the scans (`tex/tables/`) |
| Certificate of Correction | Page 156 of the scan |

**The OCR text layer is not used as a source anywhere.** It is used only to
locate things, and even that is confirmed by looking at the page.

The five corrections in the Certificate of Correction (July 14, 2009) are
applied inline to the body text and the claims, and the certificate itself is
reproduced at the end of the document.

Where a drawing sheet carries an obvious typo of its own (`PutChart`,
`CLI_PASSWOWRD`, `107` where `IO7` is meant, `Error! Reference source not
found.` left in by the word processor), the transcription keeps it as printed
and flags it in a comment at the top of the table file, so it is not mistaken
for a transcription error later.
`TYPOS.md` lists all of them in one place, in case any are ever worth
correcting.

## Layout

This is deliberately not a facsimile: the body is set in a single column, with
no column numbers and no every-fifth-line margin numbering. Column and line
numbers quoted in the Certificate of Correction refer to the printed patent,
not to this document.

## Tools

- `tools/gp2tex.py`: Google Patents HTML to LaTeX
- `tools/trace_figs.py`: sheet to cropped, upright, traced vector PDF
- `tools/contact_sheet.py`: contact sheets used to classify the 124 sheets
- `tools/table_bands.py`: trimmed, upright, high-resolution bands of a sheet,
  for transcribing tables
- `tools/gen_drawings.py`: builds `tex/drawings.tex` from `tex/sheets.json`
- `tools/check_text.py`: word-diffs the built PDF against the source text

`tex/sheets.json` is the hand-made map of the 124 drawing sheets: figure label,
diagram or table, and the rotation needed to bring the sheet upright.

Needs texlive, poppler-utils, potrace, ImageMagick, and Python with Pillow and
numpy. `latexmk` is not required.

## Verification

`make check` reports the word-level agreement between the built PDF and the
source text, and fails if it finds more than the 24 differences known today.
Those are the Certificate of Correction fixes, which the reference text
predates; the Claims heading and "What is claimed is:", which the document
adds; `≠`, which the text layer carries as a combining slash over `=`; and
tokenization noise where the source HTML splits words across markup. The
build is free of overfull boxes.