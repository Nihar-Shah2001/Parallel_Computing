# Build the notes. Requires a TeX distribution with latexmk (TeX Live / MacTeX).
# Requires python3 for `make check`.
.PHONY: all pdf check watch clean distclean

all: pdf

# Build build/notes.pdf and copy it to ./notes.pdf (the committed PDF)
pdf:
	latexmk notes.tex
	cp build/notes.pdf notes.pdf
	python3 scripts/check.py

# Check images, labels, references and citations (and the build log, if any)
check:
	python3 scripts/check.py

# Rebuild on every save
watch:
	latexmk -pvc notes.tex

# Remove build artefacts, keep the committed notes.pdf
clean:
	latexmk -c notes.tex
	rm -rf build

distclean: clean
	rm -f notes.pdf
