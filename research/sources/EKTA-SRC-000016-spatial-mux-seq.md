---
id: EKTA-SRC-000016
title: "Multiplexed spatial mapping of chromatin features, transcriptome and proteins in tissues"
source_type: original-research-article
publisher: "Nature Methods"
authors: "Pengfei Guo et al."
published: 2025-01-27
accessed: 2026-12-15
volume_pages: "22, 520–529 (2025)"
doi: "10.1038/s41592-024-02576-0"
url: "https://www.nature.com/articles/s41592-024-02576-0"
data:
  - "GEO: GSE263333"
code:
  - "https://github.com/liranmao/Spatial_multi_omics"
  - "Zenodo: https://doi.org/10.5281/zenodo.13964086"
status: RESEARCHED
evidence_role: primary-research
license_access: "Article-level reuse terms and third-party asset rights require verification."
related_source: EKTA-SRC-000012
---
# Spatial-Mux-seq — Primary Research Source Record

## Research question and method
Spatial-Mux-seq is a spatially resolved multimodal assay designed to profile five molecular modalities in tissue: two histone modifications, chromatin accessibility, whole-transcriptome RNA and a panel of proteins.

## Reported applications
The authors apply the method to mouse embryos and mouse brains. Their reported analyses integrate epigenetic marks, chromatin accessibility, gene expression and protein measurements to characterize cellular states and spatial relationships during tissue development.

## Data and software
- Raw and processed data: GEO GSE263333.
- Analysis pipeline and reproduction instructions: https://github.com/liranmao/Spatial_multi_omics.
- Zenodo archive: DOI 10.5281/zenodo.13964086.
- Reported reference genome: mouse GRCm38.

## Appraisal and limitations
- Evidence role: original research article; findings are author-reported.
- Five-modality profiling is specific to the assay and sample context described; it does not establish that all tissue types or analytes can be profiled with equal quality.
- Cross-modal integration must retain assay-specific detection limits, spatial resolution and missingness.
- EKTA has not reproduced the assay or independently benchmarked its performance.
- Article-level license and third-party material terms must be checked before reuse.

## EKTA extraction targets
1. Modality-specific assay chemistry and measurement sequence.
2. Spatial registration and cross-modal alignment.
3. Tissue preparation, imaging and sequencing requirements.
4. Per-modality QC, sensitivity and spatial resolution.
5. GEO data and analysis pipeline environment.

## Status
- Article identity, modality summary, dataset and code pointers: RESEARCHED.
- Full supplementary extraction and metric normalization: NOT RUN.
- Independent reproduction: NOT RUN.
