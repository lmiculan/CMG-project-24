#!/usr/bin/env bash
set -euo pipefail

MAG_DIR="../data/mags"
TAXWF_OUT="../data/taxwf_out"
GENUS_OUT="../data/checkm_output_genus"
PHYLO_OUT="../data/phyloplan_out/ppa_m"
ROARY_OUT="../data/roary_out_w_aln"

THREADS="${THREADS:-8}"

mkdir -p "${TAXWF_OUT}" "${GENUS_OUT}" "${PHYLO_OUT}" "${ROARY_OUT}"

# 1. CheckM quality check (domain Bacteria)
conda activate checkm
checkm taxonomy_wf domain Bacteria "${MAG_DIR}" "${TAXWF_OUT}" -t "${THREADS}"
conda deactivate

# 2. PhyloPhlAn taxonomic profiling against CMG2425
conda activate ppa
phylophlan_metagenomic \
  -i "${MAG_DIR}" \
  -o "${PHYLO_OUT}" \
  --nproc "${THREADS}" \
  -n 1 \
  -d CMG2425 \
  --database_folder "${CMG2425_DB_DIR}" \
  --verbose
conda deactivate


# 3. CheckM quality check (genus Dialister)
conda activate checkm
checkm taxonomy_wf genus Dialister "${MAG_DIR}" "${GENUS_OUT}" -t "${THREADS}"
conda deactivate

# 4. Prokka annotation
bash scripts/prokka_dirrun.sh

# 5. Roary pan-genome analysis
conda activate roary
roary -e \
 -n \
 -v \
 -p "${THREADS}" \
 -f "${ROARY_OUT}" "${MAG_DIR}"/*.gff

# 6. Build core gene phylogeny
FastTreeMP -pseudo \ 
    -spr 4 \
    -mlacc 2 \
    -slownni \
    -fastest \ 
    -no2nd \ 
    -mlnni 4 \
    -gtr \
    -nt \
    -out roary_out_w_aln/core_gene_phylogeny.nwk roary_out_w_aln/core_gene_alignment.aln
conda deactivate
