#!/usr/bin/env python3
"""Consistency checks for the notes. Run from the repo root: `make check`.

Errors (exit code 1):
  - a figure path that does not exist
  - an image in images/ that no chapter uses
  - a \\label defined twice
  - a \\ref to a label that does not exist
  - a \\cite key that is not in references.bib, or a key defined twice there
  - a chapter file that notes.tex (or a chapter.tex) never \\inputs
  - after a build: any LaTeX, class, package, font or pdfTeX warning in
    build/notes.log (this includes undefined references and citations),
    any BibTeX warning in build/notes.blg, text running 1pt or more into
    the margin, a page that is too tall, or an underfull (too loosely
    stretched) line or page
Warnings:
  - bibliography entries that are never cited
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors, warnings = [], []


def strip_comments(text):
    # Drop everything after an unescaped %, line by line.
    return "\n".join(re.sub(r"(?<!\\)%.*", "", line) for line in text.splitlines())


tex_files = sorted((ROOT / "chapters").rglob("*.tex"))
sources = {p: strip_comments(p.read_text(encoding="utf-8")) for p in tex_files}
main = strip_comments((ROOT / "notes.tex").read_text(encoding="utf-8"))


def where(path, text, pos):
    return f"{path.relative_to(ROOT)}:{text.count(chr(10), 0, pos) + 1}"


# --- every chapter file is \input somewhere --------------------------------
inputs = set()
for text in [main, *sources.values()]:
    inputs.update(re.findall(r"\\input\{([^}]+)\}", text))
for p in tex_files:
    rel = p.relative_to(ROOT).with_suffix("").as_posix()
    if rel not in inputs:
        errors.append(f"{rel}.tex is never \\input")

# --- figures ---------------------------------------------------------------
used_images = set()
for p, text in sources.items():
    for m in re.finditer(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", text):
        img = m.group(1)
        used_images.add(img)
        if not (ROOT / img).is_file():
            errors.append(f"{where(p, text, m.start())}: missing image {img}")
for img in sorted((ROOT / "images").rglob("*")):
    if img.is_file() and img.name != ".DS_Store":
        rel = img.relative_to(ROOT).as_posix()
        if rel not in used_images:
            errors.append(f"unused image {rel}")

# --- labels and references -------------------------------------------------
labels = {}
for p, text in sources.items():
    # \label{...}, plus label=... inside lstlisting/tcolorbox options
    for m in re.finditer(r"\\label\{([^}]+)\}|\blabel=\{?([^,}\]\s]+)", text):
        key = m.group(1) or m.group(2)
        if key in labels:
            errors.append(f"{where(p, text, m.start())}: duplicate label {key} (first at {labels[key]})")
        else:
            labels[key] = where(p, text, m.start())
for p, text in sources.items():
    for m in re.finditer(r"\\(?:eq|auto|page|name|c|C)?ref\{([^}]+)\}", text):
        for key in m.group(1).split(","):
            if key.strip() not in labels:
                errors.append(f"{where(p, text, m.start())}: \\ref to undefined label {key.strip()}")

# --- citations -------------------------------------------------------------
bib = (ROOT / "references.bib").read_text(encoding="utf-8")
bib_keys = re.findall(r"^\s*@\w+\s*\{\s*([^,\s]+)\s*,", bib, flags=re.M)
seen = set()
for key in bib_keys:
    if key in seen:
        errors.append(f"references.bib: duplicate key {key}")
    seen.add(key)
cited = set()
for p, text in sources.items():
    for m in re.finditer(r"\\cite\w*\*?(?:\[[^\]]*\])*\{([^}]+)\}", text):
        for key in (k.strip() for k in m.group(1).split(",")):
            cited.add(key)
            if key not in seen:
                errors.append(f"{where(p, text, m.start())}: \\cite of unknown key {key}")
for key in sorted(seen - cited):
    warnings.append(f"references.bib: {key} is never cited")

# --- build log (only if a build has been run) ------------------------------
log = ROOT / "build" / "notes.log"
if log.is_file():
    text = log.read_text(encoding="latin-1")
    # Every warning from LaTeX, a class, a package or pdfTeX fails the check
    # (undefined references and citations are LaTeX warnings too)
    for m in re.finditer(r"\b(?:LaTeX(?: Font)?|Package \S+|Class \S+|pdfTeX) [Ww]arning[^\n]*", text):
        errors.append(f"build/notes.log: {m.group(0)}")
    # Text running into the margin (ignore overflows under 1pt, invisible in print)
    for m in re.finditer(r"Overfull \\hbox \(([\d.]+)pt too wide\) ([^\n]*)", text):
        if float(m.group(1)) >= 1.0:
            errors.append(f"build/notes.log: text runs {m.group(1)}pt into the margin, {m.group(2)}")
    for m in re.finditer(r"Overfull \\vbox \(([\d.]+)pt too high\)", text):
        errors.append(f"build/notes.log: page content {m.group(1)}pt too tall for the page")
    # Lines or pages stretched too far (TeX reports badness above 1000)
    for m in re.finditer(r"Underfull \\hbox \(badness (\d+)\) ([^\n]*)", text):
        errors.append(f"build/notes.log: line stretched too loose (badness {m.group(1)}), {m.group(2)}")
    for m in re.finditer(r"Underfull \\vbox \(badness (\d+)\) ([^\n]*)", text):
        errors.append(f"build/notes.log: page stretched too loose (badness {m.group(1)}), {m.group(2)}")

# BibTeX warnings (e.g. a required field missing from an entry)
blg = ROOT / "build" / "notes.blg"
if blg.is_file():
    for m in re.finditer(r"^Warning--[^\n]*", blg.read_text(encoding="latin-1"), flags=re.M):
        errors.append(f"build/notes.blg: BibTeX {m.group(0)}")

for w in warnings:
    print(f"warning: {w}")
for e in errors:
    print(f"error: {e}")
print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
sys.exit(1 if errors else 0)
