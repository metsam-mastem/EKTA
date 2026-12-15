---
id: EKTA-SRC-000028
title: "Benchmarking methods for mapping functional connectivity in the brain"
source_type: original-research-analysis
publisher: "Nature Methods"
authors: "Zhen-Qi Liu et al."
published: 2025-06-06
accessed: 2026-12-15
volume_pages: "22, 1593–1602 (2025)"
doi: "10.1038/s41592-025-02704-4"
url: "https://www.nature.com/articles/s41592-025-02704-4"
software:
  - "pyspi v0.4.1, commit c19d06"
status: RESEARCHED
evidence_role: primary-analysis
license_access: "Article CC BY 4.0; software and dataset licenses require separate verification."
related_source: EKTA-SRC-000012
---
# Functional Connectivity Statistics Benchmark — Primary Research Source Record

## Research question and method
The study compares 239 pairwise interaction statistics for constructing functional-connectivity networks from resting-state fMRI. It evaluates network hubs, weight–distance relationships, structure–function coupling, correspondence with other neurophysiological networks, individual fingerprinting and brain–behaviour prediction.

## Reported result
The authors find substantial quantitative and qualitative variation among pairwise statistics. Covariance, precision and distance measures show desirable properties on selected criteria, but the preferred statistic varies by research question and intended mechanism. The study explicitly challenges the default use of Pearson correlation as a universal choice.

## Methods and computational provenance
- Main HCP-YA cohort: 326 unrelated participants.
- Sensitivity and generalization analyses use six additional fMRI datasets.
- Pairwise statistics were calculated using pyspi v0.4.1, commit c19d06.
- The paper reports 239 final statistics after filtering measures with excessive runtime, zero variance or non-finite values.

## Appraisal and limitations
- Evidence role: original research Analysis; findings are author-reported.
- Results depend on preprocessing, parcellation, atlas resolution, motion handling, global signal regression and sample composition.
- There is no single best pairwise statistic for all network questions; selection should be mechanism- and task-specific.
- EKTA has not independently reproduced the 239-statistic benchmark.
- Do not interpret functional connectivity as direct anatomical connectivity or causal communication without additional evidence.

## EKTA extraction targets
1. Full 239-statistic catalogue and six statistic families.
2. Mathematical definitions, assumptions and computational costs.
3. Sensitivity to preprocessing and atlas choices.
4. Network-level evaluation criteria and their trade-offs.
5. Dataset provenance and reproducibility of pyspi calculations.

## Status
- Article identity, cohort/method summary, reported result and pyspi version: RESEARCHED.
- Full statistic catalogue and supplementary extraction: NOT RUN.
- Independent reproduction: NOT RUN.
