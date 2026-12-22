---
id: EKTA-SRC-000023
title: "Challenging the Astral mass analyzer to quantify up to 5,300 proteins per single cell at unseen accuracy to uncover cellular heterogeneity"
source_type: original-research-article
publisher: "Nature Methods"
authors: "Julia A. Bubis et al."
published: 2025-01-16
accessed: 2026-12-15
volume_pages: "22, 510–519 (2025)"
doi: "10.1038/s41592-024-02559-1"
url: "https://www.nature.com/articles/s41592-024-02559-1"
data:
  - "ProteomeXchange / PRIDE: PXD049412"
code:
  - "https://github.com/SimpleNumber/SCP_on_AstralMS"
  - "https://figshare.com/projects/SCP_on_AstralMS/226800"
status: RESEARCHED
evidence_role: primary-research
license_access: "CC BY 4.0 article license reported by publisher; verify repository and third-party asset terms separately."
related_source: EKTA-SRC-000012
---
# Orbitrap Astral Ultra-Low-Input Proteomics — Primary Research Source Record

## Research question and method
The study optimizes ultra-low-input, label-free mass-spectrometry proteomics using an Orbitrap Astral mass spectrometer, FAIMS Pro interface and nanoflow LC. The authors optimize gradient length, acquisition settings and database-search strategies, and assess quantitative performance with two-proteome mixtures.

## Reported capability
The authors report up to 7,400 protein groups from 250 pg of HeLa peptides at 50 samples/day, and between 1,801 and more than 5,300 protein groups from individual A549 cells depending on cell size and search strategy. They also report separation of twofold abundance differences at single-cell-level input under the tested conditions.

## Data and software
- Raw proteomics data, Spectronaut search results and FASTA files: PRIDE PXD049412.
- Analysis and figure code: https://github.com/SimpleNumber/SCP_on_AstralMS.
- Supplementary analysis project: https://figshare.com/projects/SCP_on_AstralMS/226800.

## Appraisal and limitations
- Evidence role: original research article; results are author-reported.
- Protein-group counts vary with cell size, library/search strategy, acquisition settings and filtering; do not treat the maximum as a universal per-cell yield.
- The authors report increasing coefficient of variation at lower protein abundance and a throughput/coverage trade-off.
- Three authors are employees of Thermo Fisher Scientific; retain this competing-interest disclosure when interpreting instrument-specific comparisons.
- EKTA has not reproduced the mass-spectrometry workflow.

## EKTA extraction targets
1. Sample-input versus protein-group yield curves.
2. DIA gradient length and samples-per-day trade-offs.
3. False-discovery and entrapment evaluation.
4. Quantitative accuracy, precision and abundance-dependent CV.
5. Instrument and column dependencies.
6. Benchmark comparability against Chip-Tip and other single-cell proteomics methods.

## Status
- Article identity, key reported metrics, PRIDE dataset, code and competing-interest disclosure: RESEARCHED.
- Full supplementary table extraction and harmonized metric comparison: NOT RUN.
- Independent reproduction: NOT RUN.
