# Notes on Parallel Computing

Notes on parallel computing and high-performance computing (HPC), written for the course *Introduction to Scalable Systems and Parallel Programming* at the Indian Institute of Science (IISc), Bangalore.

They cover computer and parallel architectures, the main programming models (**OpenMP**, **MPI** and **CUDA**), and parallel algorithms and applications. They are meant as a study reference for students, researchers and engineers, including readers from outside computer science.

## Read the notes

[Download the latest PDF](https://github.com/Nihar-Shah2001/Parallel_Computing/releases/latest/download/notes.pdf) (from [GitHub Releases](https://github.com/Nihar-Shah2001/Parallel_Computing/releases/latest)).

The notes are a working draft. Corrections and suggestions are very welcome via [issues](https://github.com/Nihar-Shah2001/Parallel_Computing/issues/new/choose).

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

## Citing

If you use these notes in your work, please cite them. GitHub's **Cite this repository** button (in the sidebar) gives the citation in APA and BibTeX, from [`CITATION.cff`](CITATION.cff).

```bibtex
@misc{shah2027parallel,
  author       = {Shah, Nihar},
  title        = {Notes on Parallel Computing},
  year         = {2027},
  howpublished = {\url{https://github.com/Nihar-Shah2001/Parallel_Computing}},
  note         = {PDF lecture notes}
}
```
