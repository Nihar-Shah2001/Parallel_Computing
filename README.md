#  Notes on Parallel Computing

This repository contains my comprehensive **Parallel Computing Notes** written in LaTeX as part of my coursework for Introduction to Scalable Systems and Parallel Programming at Indian Institute of Science (IISc), Bangalore.  
It serves as both a study reference and a practical resource for students, researchers, and professionals especially from non-CS background working in **High Performance Computing (HPC)**, **MPI**, **OpenMP**, **CUDA**, and related parallel programming paradigms.

**Read the notes:** [download the PDF](https://github.com/Nihar-Shah2001/Parallel_Computing/releases/latest/download/notes.pdf) from the [latest release](https://github.com/Nihar-Shah2001/Parallel_Computing/releases/latest)

---

## Contents

### Part I: Foundations
| # | Chapter | Topics |
|---|---------|--------|
| 1 | [Computer Architecture](chapters/01-computer-architecture.tex) | Data representation, computer organization, caches (direct-mapped, associative), cache-aware programming, vector operations |
| 2 | [Parallel Architectures](chapters/02-parallel-architectures.tex) | Flynn's taxonomy, shared vs. distributed memory, UMA/NUMA, cache coherence, false sharing |
| 3 | [Interconnection Networks](chapters/03-interconnection-networks.tex) | Bus, crossbar, multistage, mesh, hypercube and tree networks; diameter, connectivity, bisection width, cost |
| 4 | [Parallel Programming Principles](chapters/04-parallel-programming-principles.tex) | Speedup, efficiency, Amdahl's law, decomposition, orchestration, mapping |

### Part II: Parallel Programming Models
| # | Chapter | Topics |
|---|---------|--------|
| 5 | [OpenMP](chapters/05-openmp.tex) | Fork-join, parallel and work-sharing constructs, synchronization, data scoping, library routines, locks |
| 6 | [MPI](chapters/06-mpi.tex) | Point-to-point, blocking/non-blocking, communication modes, collectives and their implementations, communicators, process topologies |
| 7 | [MPI-2](chapters/07-mpi-2.tex) | Parallel I/O, derived datatypes, I/O optimization, one-sided communication, extended collectives |
| 8 | [GPUs and CUDA](chapters/08-gpu-cuda.tex) | GPU architecture, memory spaces, kernels, warps, matrix multiplication, reduction, scan, optimization, occupancy |

### Part III: Parallel Algorithms and Applications
| # | Chapter | Topics |
|---|---------|--------|
| 9  | [PRAM Model](chapters/09-pram-model.tex) | EREW/CREW/CRCW, reduction, prefix sum, merging, enumeration sort |
| 10 | [Parallel Algorithms](chapters/10-parallel-algorithms/) | Sorting (quicksort, bitonic, sample sort), graph algorithms, FFT, dense and sparse linear algebra |
| 11 | [Parallel Applications](chapters/11-parallel-applications/) | Machine learning, deep learning, molecular dynamics, adaptive meshes, N-body simulations, scheduling, bioinformatics, Game of Life |

---

## Repository layout

```
notes.tex              Main file: document setup and the list of chapters
references.bib         Bibliography
scripts/check.py       Consistency checks (run by `make` and by CI)
.github/workflows/     CI: runs the checks and builds the PDF on every push and pull request
preamble/
  packages.tex         \usepackage lines (order matters)
  style.tex            Page style, headers, hyperlinks, chapter/TOC format
  environments.tex     Code listings, example/intuition/note boxes, pseudocode
chapters/
  01-...tex - 09-...tex          One file per chapter
  10-parallel-algorithms/        One file per topic, tied together by chapter.tex
  11-parallel-applications/      One file per topic, tied together by chapter.tex
images/
  01-computer-architecture/ ...  Figures, one folder per chapter
```

To add a topic to chapter 10 or 11, create a new file in that folder and `\input` it from the folder's `chapter.tex`. To add a chapter, create `chapters/NN-name.tex` and `\input` it from `notes.tex`. Put its figures in `images/NN-name/`.

## Building

You need a TeX distribution with `latexmk` (TeX Live or MacTeX) and `python3`.

```sh
make          # builds build/notes.pdf, then runs the checks
make check    # runs the checks on the sources and the last build
make watch    # rebuilds on every save
make clean    # removes the build/ folder
```

Running `latexmk` alone also works: `.latexmkrc` sends all build output to `build/`, which git ignores. The PDF is not committed; it is published as a release (see below).

`make check` fails if:
- a figure is missing, or an image in `images/` is not used by any chapter (delete a figure when you stop using it)
- a label is defined twice, or a `\ref` or `\cite` points at nothing
- the last build printed **any** LaTeX, package, font or pdfTeX warning, or BibTeX printed any warning
- text runs into the margin, a page is too tall for its content, or TeX reports an underfull (too loosely stretched) line or page

GitHub Actions runs the same checks on every push and pull request, so a change that adds a warning shows up as a failed check.

## Releasing the PDF

On `main`, with your changes pushed and the [GitHub CLI](https://cli.github.com/) installed and logged in:

```sh
make release              # tag = today's date, e.g. 2026-12-31
make release TAG=v2.0     # or choose the tag
```

This builds the notes, runs the checks, and publishes `build/notes.pdf` as a GitHub release. The README's download link always points at the latest release.

## License
This work is licensed under the [Creative Commons Attribution-NonCommercial 4.0 International License](https://creativecommons.org/licenses/by-nc/4.0/).

You are free to:
- Share — copy and redistribute the material in any medium or format
- Adapt — remix, transform, and build upon the material

Under the following terms:
- Attribution — You must give appropriate credit, provide a link to the license, and indicate if changes were made.
- NonCommercial — You may not use the material for commercial purposes.
