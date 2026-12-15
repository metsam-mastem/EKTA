---
id: EKTA-SRC-000020
title: "Novae: a graph-based foundation model for spatial transcriptomics data"
source_type: original-research-article
publisher: "Nature Methods"
authors: "Quentin Blampey et al."
published: 2025-12-10
accessed: 2026-12-15
volume_pages: "22, 2539–2550 (2025)"
doi: "10.1038/s41592-025-02899-6"
url: "https://www.nature.com/articles/s41592-025-02899-6"
code:
  - "https://github.com/MICS-Lab/novae"
  - "Zenodo: https://doi.org/10.5281/zenodo.16785552"
data:
  - "Hugging Face: https://huggingface.co/datasets/MICS-Lab/novae"
status: RESEARCHED
evidence_role: primary-research
license_access: "Check package, pretrained weights, datasets and article license separately before commercial or redistributed use."
related_source: EKTA-SRC-000012
---
# Novae — Primary Research Source Record

## Research question and model
Novae is a graph-based foundation model designed to represent cells in their spatial context from spatial transcriptomics data. The authors report training on nearly 30 million cells across 18 tissues.

Reported capabilities include zero-shot spatial-domain inference across multiple gene panels, tissues and technologies, batch-effect correction and hierarchical spatial-domain organization.

## Code and data
- Python package: https://github.com/MICS-Lab/novae.
- Zenodo archive: DOI 10.5281/zenodo.16785552.
- Datasets: https://huggingface.co/datasets/MICS-Lab/novae.
- The repository includes scripts for downloading the MERSCOPE, Xenium and CosMX datasets used in the paper.

## Appraisal and limitations
- Evidence role: original research article; performance claims are author-reported.
- Zero-shot transfer must be assessed separately for each platform, panel, tissue and domain shift.
- Batch correction and hierarchical domain inference require independent checks for biological-signal preservation and false merging/splitting.
- Dataset licensing and model-weight licensing require separate review.
- EKTA has not reproduced the training or downstream evaluations.

## EKTA extraction targets
1. Spatial graph construction and node/edge semantics.
2. Graph representation and pretraining objectives.
3. Cross-panel and cross-platform transfer benchmarks.
4. Batch correction and hierarchy quality metrics.
5. Dataset provenance, model artifact and inference requirements.

## Status
- Article identity, model summary, code and dataset pointers: RESEARCHED.
- Full benchmark/supplement extraction: NOT RUN.
- Independent reproduction: NOT RUN.
