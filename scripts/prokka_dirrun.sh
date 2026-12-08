#!/bin/bash
# Setting conda base path
CONDA_BASE=$(conda info --base)
source $CONDA_BASE/etc/profile.d/conda.sh
# Deactivating any pre-existing conda environment
conda deactivate
# Activating conda environment
conda activate prokka
mkdir prokka_out

# Running prokka on all the files in mags directory
for file in mags/*.fna
do
    # Running prokka on each file
    prokka --compliant \
        --outdir ../data/prokka_out/$(basename $file .fna) \
        --prefix $(basename $file .fna) $file
done

# Deactivating conda environment
conda deactivate