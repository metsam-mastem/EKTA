---
id: EKTA-SRC-000014
title: "Single-cell ultra-high-throughput multiplexed chromatin and RNA profiling reveals gene regulatory dynamics"
source_type: original-research-article
publisher: "Nature Methods"
authors: "Sara Lobato-Moreno et al."
published: 2025
accessed: 2026-12-15
volume_pages: "22, 1213–1225 (2025)"
doi: "10.1038/s41592-025-02700-8"
url: "https://www.nature.com/articles/s41592-025-02700-8"
data:
  - "GEO: GSE253165 (species-mixing experiment)"
  - "EGA: EGAD50000001206 (macrophage polarization)"
  - "EGA: EGAD50000001204 (T-cell differentiation)"
  - "EGA: EGAD50000001205 (arrayed CRISPR screen)"
code:
  - "https://git.embl.de/grp-zaugg/sum-seq_analysis"
status: RESEARCHED
evidence_role: primary-research
license_access: "Article and asset-specific reuse terms require verification; metadata and EKTA-authored synthesis only."
related_source: EKTA-SRC-000012
---
# SUM-seq — Primary Research Source Record

## Research question and method
The study presents single-cell ultra-high-throughput multiplexed sequencing (SUM-seq), a method for jointly profiling chromatin accessibility and gene expression in single nuclei. It combines sample-specific indexing of ATAC and RNA modalities with a second microfluidic droplet barcode. Multiple nuclei may occupy a droplet; the combined sample-index and droplet-barcode pair is used to resolve nuclei.

## Reported capability
The paper reports profiling up to 1.5 million cells in one 10x Chromium channel in its described workflow. Demonstrations include species mixing, macrophage polarization time courses, primary T-cell subsets and arrayed CRISPR interference/activation screens. The article reports 16–54 sample multiplexing in several experiments.

These are study-specific results, not guaranteed performance specifications for every laboratory, sample type or instrument configuration.

## Data and software
- Species-mixing experiment: GEO GSE253165.
- Macrophage polarization, T-cell differentiation and arrayed CRISPR-screen datasets: EGA identifiers EGAD50000001206, EGAD50000001204 and EGAD50000001205, respectively.
- Analysis source code: https://git.embl.de/grp-zaugg/sum-seq_analysis.
- The article also describes a Snakemake preprocessing pipeline; its exact upstream repository reference should be captured from the article bibliography during full methods extraction.

## Reported limitations
The authors report that some cell types, particularly monocytes in their tested conditions, can clump during protocol handling. They also report lower gene-expression complexity than lower-throughput droplet-based multiomic methods such as 10x Multiome or ISSAAC-seq, while chromatin-accessibility complexity was reported as comparable. These limitations must accompany any performance summary.

## Appraisal
- Evidence role: original research article; author-reported findings.
- The article provides experimental demonstrations and comparisons, but EKTA has not independently reproduced the assay.
- Throughput, recovery, collision rate and library complexity must be compared only under matched experimental conditions.
- Dataset access is mixed: some public repository data and controlled-access EGA records.
- The article's code, data and supplementary materials must be version-pinned before computational reproduction.

## EKTA extraction targets
1. Two-stage sample/droplet indexing and demultiplexing.
2. RNA/ATAC library construction and matching.
3. Sample multiplexing, droplet overloading and collision control.
4. Throughput, recovery, ambient material and library-complexity metrics.
5. Sample handling, fixation and cryopreservation constraints.
6. Snakemake pipeline and downstream analysis graph.

## Status
- Article identity and abstract/full-text search findings: RESEARCHED.
- Key datasets and analysis repository: RESEARCHED.
- Full protocol and supplementary extraction: NOT RUN.
- Independent reproduction: NOT RUN.
- Engineering transfer: PROPOSED only.
