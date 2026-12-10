PYTHON := python

ORGMK_FILES := $(shell find orgmk -type f)
PDFS := notes.pdf notes-folded.pdf

.PHONY: all all-versions clean watch

all: notes.pdf

all-versions: $(PDFS)

notes.tex: notes.org run-org-conversion.sh orgmk-extra-conf.el $(ORGMK_FILES)
	./run-org-conversion.sh

notes-folded.tex: notes.tex
	grep -v '\\showhiddentrue' "$<" > "$@"

ifneq ($(shell command -v latexrun),)
$(PDFS): %.pdf: %.tex
	latexrun --verbose-cmds -O out "$<"
else
$(PDFS): %.pdf: %.tex
	mkdir -p out
	pdflatex -output-directory=out "$<"
	pdflatex -output-directory=out "$<"
	pdflatex -output-directory=out "$<"
	cp "out/$*.pdf" "$@"
endif

clean:
	rm -rf out
	rm -f $(PDFS) $(PDFS:.pdf=.tex)

watch:
	git ls-files | entr $(MAKE) all
