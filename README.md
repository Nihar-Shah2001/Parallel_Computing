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

## References

Every source cited in the notes, listed under the chapter that first cites it.

### 1. Computer Architecture

- Bryant, R. E., & O'Hallaron, D. R. (2016). *Computer Systems: A Programmer's Perspective* (3rd ed.). Pearson.
- NPTEL (2020). *Introduction, Flynn's Taxonomy, and Memory-based Classification*. Lectures 1–4 from the NPTEL High Performance Computing Course. <https://www.youtube.com/watch?v=1jYOBr-orpk&list=PLm6ShqSrKDxPEU6TDUUxE02M_sMc1mn0B>
- Rajaraman, V. (2016). IEEE standard for floating point numbers. *Resonance*, 21, 11–30.

### 2. Parallel Architectures

- Lawrence Livermore National Laboratory (2023). *Introduction to Parallel Computing*. <https://hpc.llnl.gov/training/tutorials/introduction-parallel-computing>

### 3. Interconnection Networks

- Kumar, V., Grama, A., Gupta, A., & Karypis, G. (1994). *Introduction to Parallel Computing: Design and Analysis of Algorithms*. Benjamin/Cummings.

### 4. Parallel Programming Principles

- Culler, D., Singh, J. P., & Gupta, A. (1998). *Parallel computer architecture: a hardware/software approach*. Elsevier.
- Williams, S., Waterman, A., & Patterson, D. (2009). Roofline: an insightful visual performance model for multicore architectures. *Communications of the ACM*, 52(4), 65–76.

### 5. OpenMP

- Intel Software (2014). *OpenMP Lectures - YouTube Playlist*. <https://m.youtube.com/watch?v=nE-xN4Bf8XI&pp=ygUVT3Blbk1QIGxlY3R1cmVzIGludGVs>
- Lawrence Livermore National Laboratory (2021). *OpenMP Tutorial*. <https://hpc.llnl.gov/tutorials/openMP>
- OpenMP Architecture Review Board (2025). *The Official OpenMP Website*. <https://www.openmp.org/>

### 6. MPI

- NPTEL (2020). *Message Passing Interface (MPI)*. Lectures 38–41 from the NPTEL High Performance Computing Course. <https://www.youtube.com/watch?v=1jYOBr-orpk&list=PLm6ShqSrKDxPEU6TDUUxE02M_sMc1mn0B>
- Quinn, M. J. (1994). *Parallel Computing: Theory and Practice* (2nd ed.). McGraw-Hill.
- Snir, M., Otto, S., Huss-Lederman, S., Walker, D., & Dongarra, J. (1998). *MPI: The Complete Reference, Volume 1: The MPI Core* (2nd ed.). MIT Press.
- Thakur, R., & Gropp, W. D. (2003). Improving the performance of collective operations in MPICH. In *European Parallel Virtual Machine/Message Passing Interface Users’ Group Meeting*, pp. 257–267.
- Thakur, R., Rabenseifner, R., & Gropp, W. (2005). Optimization of collective communication operations in MPICH. *The International Journal of High Performance Computing Applications*, 19(1), 49–66.

### 7. MPI-2

- Message Passing Interface Forum (1997). *MPI-2: Extensions to the Message-Passing Interface*. Technical report, University of Tennessee. <https://www.mcs.anl.gov/research/projects/mpi/mpi-standard/mpi-report-2.0/mpi2-report.htm>
- Thakur, R., Gropp, W., & Lusk, E. (1998). A case for using MPI's derived datatypes to improve I/O performance. In *SC'98: Proceedings of the 1998 ACM/IEEE Conference on Supercomputing*, pp. 1–1.

### 8. GPUs and CUDA

- NVIDIA Corporation (2020). *NVIDIA A100 Tensor Core GPU Architecture*. Whitepaper.
- NVIDIA Corporation (2011). *CUDA C Programming Guide*. NVIDIA Corporation.
- Oster, B. (2008). *Advanced CUDA*.

### 9. PRAM Model

- Pacheco, P. (2011). *An introduction to parallel programming*. Elsevier.

### 10. Parallel Algorithms

- Demmel, J., Grigori, L., Hoemmen, M., & Langou, J. (2008). Communication-optimal parallel and sequential QR and LU factorizations: theory and practice. *arXiv preprint arXiv:0806.2159*.
- Gebremedhin, A. H., & Manne, F. (2000). Scalable parallel graph coloring algorithms. *Concurrency: Practice and Experience*, 12(12), 1131–1146.
- Gebremedhin, A. H., Lassous, I. G., Gustedt, J., & Telle, J. A. (2003). Graph coloring on coarse grained multicomputers. *Discrete Applied Mathematics*, 131(1), 179–198.
- Geist, G., & Ng, E. (1989). Task scheduling for parallel sparse Cholesky factorization. *International Journal of Parallel Programming*, 18(4), 291–314.
- George, A., & Liu, J. W. (1989). The evolution of the minimum degree ordering algorithm. *Siam review*, 31(1), 1–19.
- Ghosh, S. et al. (2018). Distributed Louvain algorithm for graph community detection. In *2018 IEEE international parallel and distributed processing symposium (IPDPS)*, pp. 885–895.
- Gilbert, J. R., & Zmijewski, E. (1987). A parallel graph partitioning algorithm for a message-passing multiprocessor. *International Journal of Parallel Programming*, 16(6), 427–449.
- Grigori, L. (2017). Introduction to communication avoiding algorithms for direct methods of factorization in linear algebra. In *Computational Mathematics, Numerical Analysis and Applications: Lecture Notes of the XVII'Jacques-Louis Lions' Spanish-French School*, pp. 153–185.
- Grigori, L. (2016). *Communication Avoiding QR and LU*. Lecture slides, CS 294. ALPINES INRIA Rocquencourt – LJLL, UPMC. <https://who.rocq.inria.fr/Laura.Grigori/TeachingDocs/CS-294_Spr2016/Slides_CS-294_Spr2016/CS294_Spr16_CALUQR.pdf>
- Gupta, A., & Kumar, V. (1995). Parallel algorithms for forward and back substitution in direct solution of sparse linear systems. In *Proceedings of the 1995 ACM/IEEE conference on Supercomputing*, pp. 74–es.
- Gupta, A., Karypis, G., & Kumar, V. (1997). Highly scalable parallel algorithms for sparse matrix factorization. *IEEE Transactions on Parallel and Distributed Systems*, 8(5), 502–520.
- Harish, P., & Narayanan, P. J. (2007). Accelerating large graph algorithms on the GPU using CUDA. In *International conference on high-performance computing*, pp. 197–208.
- Heath, M. T. (1984). Sparse matrix computations. In *The 23rd IEEE Conference on Decision and Control*, pp. 662–665.
- Heath, M. T., Ng, E., & Peyton, B. W. (1991). Parallel algorithms for sparse linear systems. *SIAM review*, 33(3), 420–460.
- Jones, M. T., & Plassmann, P. E. (1993). A parallel graph coloring heuristic. *SIAM Journal on Scientific Computing*, 14(3), 654–669.
- Kale, L. V., Richards, B. H., & Allen, T. D. (1995). Efficient parallel graph coloring with prioritization. In *International Workshop on Parallel Symbolic Languages and Systems*, pp. 190–208.
- Karypis, G., & Kumar, V. (1996). Parallel multilevel graph partitioning. In *Proceedings of international conference on parallel processing*, pp. 314–319.
- Li, X. et al. (1993). On the versatility of parallel sorting by regular sampling. *Parallel Computing*, 19(10), 1079–1103.
- Liu, J. W. (1989). Reordering sparse matrices for parallel elimination. *Parallel computing*, 11(1), 73–91.
- Liu, J. W. (1989). The multifrontal method and paging in sparse Cholesky factorization. *ACM Transactions on Mathematical Software (TOMS)*, 15(4), 310–325.
- Luby, M. (1985). A simple parallel algorithm for the maximal independent set problem. In *Proceedings of the seventeenth annual ACM symposium on Theory of computing*, pp. 1–10.
- Raghavan, P. (1998). Efficient parallel sparse triangular solution using selective inversion. *Parallel Processing Letters*, 8(01), 29–40.
- Reguly, I., & Giles, M. (2012). Efficient sparse matrix-vector multiplication on cache-based GPUs. In *2012 Innovative Parallel Computing (InPar)*, pp. 1–12.
- Shi, H., & Schaeffer, J. (1992). Parallel sorting by regular sampling. *Journal of parallel and distributed computing*, 14(4), 361–372.
- Solomonik, E., & Kale, L. V. (2010). Highly scalable parallel sorting. In *2010 IEEE International Symposium on Parallel & Distributed Processing (IPDPS)*, pp. 1–12.
- Song, F., Tomov, S., & Dongarra, J. (2012). Enabling and scaling matrix computations on heterogeneous multi-core and multi-GPU systems. In *Proceedings of the 26th ACM international conference on Supercomputing*, pp. 365–376.
- Yoo, A. et al. (2005). A scalable distributed parallel breadth-first search algorithm on BlueGene/L. In *SC'05: Proceedings of the 2005 ACM/IEEE Conference on Supercomputing*, pp. 25–25.

### 11. Parallel Applications

- Aluru, S., Futamura, N., & Mehrotra, K. (2003). Parallel biological sequence comparison using prefix computations. *Journal of Parallel and Distributed Computing*, 63(3), 264–272.
- Braun, T. D. et al. (1999). A comparison study of static mapping heuristics for a class of meta-tasks on heterogeneous computing systems. In *Proceedings. Eighth heterogeneous computing workshop (HCW'99)*, pp. 15–29.
- Campbell, P. M., Devine, K. D., Flaherty, J. E., Gervasio, L. G., & Teresco, J. D. (2003). *Dynamic octree load balancing using space-filling curves*. Technical report, Department of Computer Science, Williams College, CS-03-01.
- Grama, A. Y., Kumar, V., & Sameh, A. (1994). Scalable parallel formulations of the Barnes-Hut method for N-body simulations. In *Supercomputing'94: Proceedings of the 1994 ACM/IEEE Conference on Supercomputing*, pp. 439–448.
- Mokbel, M. F., & Aref, W. G. (2001). Irregularity in multi-dimensional space-filling curves with applications in multimedia databases. In *Proceedings of the tenth international conference on Information and knowledge management*, pp. 512–519.
- Patwary, M. M. A. et al. (2016). PANDA: Extreme scale parallel k-nearest neighbor on distributed architectures. In *2016 IEEE international parallel and distributed processing symposium (IPDPS)*, pp. 494–503.
- Plank, J. S. (1997). *An overview of checkpointing in uniprocessor and distributed systems, focusing on implementation and performance*. Technical report, Department of Computer Science, University of Tennessee, UT-CS-97-372.
- Plimpton, S., & Hendrickson, B. (1996). A new parallel method for molecular dynamics simulation of macromolecular systems. *Journal of Computational Chemistry*, 17(3), 326–337.
- Schloegel, K., Karypis, G., & Kumar, V. (1997). Multilevel diffusion schemes for repartitioning of adaptive meshes. *Journal of Parallel and Distributed Computing*, 47(2), 109–124.
- Schloegel, K., Karypis, G., & Kumar, V. (1998). Dynamic repartitioning of adaptively refined meshes. In *SC'98: Proceedings of the 1998 ACM/IEEE Conference on Supercomputing*, pp. 29–29.
- Shmueli, E., & Feitelson, D. G. (2005). Backfilling with lookahead to optimize the packing of parallel jobs. *Journal of parallel and distributed computing*, 65(9), 1090–1107.
- Singh, J. P., Holt, C., Totsuka, T., Gupta, A., & Hennessy, J. (1995). Load balancing and data locality in adaptive hierarchical N-body methods: Barnes-Hut, fast multipole, and radiosity. *Journal of Parallel and Distributed Computing*, 27(2), 118–141.
