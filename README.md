# Computational Microbial Genomics Project - A.Y. 2024-2025 (Miculan, Toffoli, Cavasin)
## Overview
Computational microbial genomics workflow developed as part of a Master's course project in Quantitative and Computational Biology at the University of Trento. The pipeline characterizes Metagenome-Assembled Genomes (MAGs) recovered from peri-implantitis metagenomic samples, spanning quality assessment, species-level taxonomic assignment, pan-genome modeling, and phylogenetic association analysis.

## Pipeline & Methods
1. **Genome Quality Control:** Evaluated MAG completeness and contamination using `CheckM` marker-gene workflows, filtering bins into high- and medium-quality tiers based on single-copy core genes.
2. **Taxonomic Assignment & SGB Profiling:** Profiled MAGs against Species-Level Genome Bins (SGBs) using `PhyloPhlAn 3.0`, assigning recovered genomes to *Dialister invisus* via Mash distance (`< 5%` threshold).
3. **Prokaryotic Annotation & Pan-Genome Modeling:** Annotated coding sequences (CDS), rRNAs, and tRNAs with `Prokka`, clustered pan-genomes with `Roary` (`95%` BLASTP identity) to quantify core, shell, and cloud partitions, and modeled open pan-genome dynamics via Heap's Law.
4. **Phylogenomics & Clinical Association:** Generated core-genome SNP alignments with `MAFFT` and `PRANK`, inferred Maximum Likelihood phylogenies with `FastTree`, and tested accessory gene associations with host clinical status using `Anpan` (Phylogenetic Generalized Linear Mixed Models).