---
id: EKTA-SRC-000018
title: "A computational pipeline for spatial mechano-transcriptomics"
source_type: original-research-article
publisher: "Nature Methods"
authors: "Adrien Hallou et al."
published: 2025-03-17
accessed: 2026-12-15
volume_pages: "22, 737–750 (2025)"
doi: "10.1038/s41592-025-02618-1"
url: "https://www.nature.com/articles/s41592-025-02618-1"
data:
  - "Zenodo: https://doi.org/10.5281/zenodo.13975707"
code:
  - "Zenodo: https://doi.org/10.5281/zenodo.13975227"
status: RESEARCHED
evidence_role: primary-research
license_access: "CC BY-NC-ND 4.0 article license reported by publisher; third-party assets and deposited code/data require separate license checks."
related_source: EKTA-SRC-000012
---
# Spatial Mechano-Transcriptomics — Primary Research Source Record

## Research question and method
The study introduces a computational framework for jointly analysing transcriptional, morphological and mechanical signals in spatial tissue data. It combines cell-image segmentation, morphometric features, image-based mechanical-force inference and spatially adjusted statistical modelling.

The reported workflow estimates cell–cell junctional tension, intracellular pressure and mechanical stress features, then associates them with spatial gene-expression patterns while accounting for spatial confounding.

## Demonstration
The authors apply the framework to seqFISH data from developing mouse embryos at embryonic day E8.5. The reported analysis explores tissue-compartment boundaries and gene modules associated with mechanical states.

## Data and code
- Data: Zenodo DOI 10.5281/zenodo.13975707.
- Code: Zenodo DOI 10.5281/zenodo.13975227.
- The article describes a Python implementation of force inference, morphometrics and transcriptomic integration.

## Appraisal and limitations
- Evidence role: original research article; findings are author-reported.
- Force inference depends on accurate cell segmentation, valid cell-contact geometry and model assumptions; invalid vertices and segmentation noise can affect inferred forces.
- Spatial associations do not by themselves establish causal direction between mechanical forces and gene expression.
- The paper's CC BY-NC-ND 4.0 article license does not authorize distribution of adapted article material; code/data licenses must be checked independently.
- EKTA has not reproduced the segmentation, force inference or statistical analysis.

## EKTA extraction targets
1. Image segmentation and cell-boundary quality controls.
2. Force inference assumptions, equations and calibration.
3. Morphometric and tensor feature definitions.
4. Spatial confounding adjustment and geoadditive structural equation models.
5. Reproducible Python environment and test datasets.

## Status
- Article identity, computational method summary, data/code pointers and article license: RESEARCHED.
- Full supplementary extraction: NOT RUN.
- Independent reproduction: NOT RUN.
