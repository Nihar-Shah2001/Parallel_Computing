# Build the notes. Requires a TeX distribution with latexmk (TeX Live / MacTeX)
# and python3. `make release` also needs the GitHub CLI (gh).
.PHONY: all pdf check watch release clean

TODAY := $(shell date +%Y-%m-%d)

all: pdf

# Build build/notes.pdf, then run the checks (any LaTeX warning fails)
pdf:
	latexmk notes.tex
	python3 scripts/check.py

# Check images, labels, references and citations (and the build logs, if any)
check:
	python3 scripts/check.py

# Rebuild on every save
watch:
	latexmk -pvc notes.tex

# Build, check, and publish build/notes.pdf as a GitHub release tagged with
# today's date. Run it on main after pushing your changes.
release: pdf
	gh release create $(TAG) build/notes.pdf --target main \
		--title "Notes on Parallel Computing ($(TAG))" --generate-notes
TAG ?= $(TODAY)

# Remove build artefacts
clean:
	latexmk -c notes.tex
	rm -rf build
