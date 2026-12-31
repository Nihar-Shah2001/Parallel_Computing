# Build the notes. Requires a TeX distribution with latexmk (TeX Live / MacTeX).
.PHONY: all pdf watch clean distclean

all: pdf

# Build build/notes.pdf and copy it to ./notes.pdf (the committed PDF)
pdf:
	latexmk notes.tex
	cp build/notes.pdf notes.pdf

# Rebuild on every save
watch:
	latexmk -pvc notes.tex

# Remove build artefacts, keep the committed notes.pdf
clean:
	latexmk -c notes.tex
	rm -rf build

distclean: clean
	rm -f notes.pdf
