# Rebuild US 6,973,517 B1 as a text-based PDF.
#
# make            build us6973517.pdf
# make text       regenerate tex/{abstract,spec,claims}.tex from the raw HTML
# make figures    trace every drawing sheet to figures/fig-NNN.pdf
# make drawings   regenerate tex/drawings.tex from tex/sheets.json
# make check      diff the built PDF's text against the source text
# make clean      remove build artifacts (keeps figures/ and raw/)

TEX      = pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build
PDF      = us6973517.pdf
GENERATED = tex/abstract.tex tex/spec.tex tex/claims.tex tex/drawings.tex
SOURCES  = us6973517.tex uspatent.sty uspatentfig.sty tex/frontmatter.tex \
           tex/certificate.tex $(GENERATED) \
           $(wildcard tex/tables/*.tex) $(wildcard tex/figures/*.tex)

.PHONY: all text figures drawings check clean

all: $(PDF)

$(PDF): $(SOURCES) figures/manifest.json | build
	TEXINPUTS=.: $(TEX) $<
	TEXINPUTS=.: $(TEX) $<
	cp build/$(PDF) $@

build:
	mkdir -p build

tex/abstract.tex tex/spec.tex tex/claims.tex: tools/gp2tex.py raw/US6973517B1-google-patents.html
	python3 tools/gp2tex.py

text:
	python3 tools/gp2tex.py

figures:
	python3 tools/trace_figs.py

figures/manifest.json: tools/trace_figs.py tex/sheets.json US6973517-searchable.pdf
	python3 tools/trace_figs.py

tex/drawings.tex: tools/gen_drawings.py tex/sheets.json raw/US6973517B1-google-patents.html
	python3 tools/gen_drawings.py

drawings:
	python3 tools/gen_drawings.py

check: $(PDF)
	python3 tools/check_text.py

clean:
	rm -rf build $(PDF)
