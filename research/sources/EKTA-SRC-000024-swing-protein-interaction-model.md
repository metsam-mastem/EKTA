---
id: EKTA-SRC-000024
title: "Sliding Window Interaction Grammar (SWING): a generalized interaction language model for peptide and protein interactions"
source_type: original-research-article
publisher: "Nature Methods"
authors: "Jane C. Siwek et al."
published: 2025-07-28
accessed: 2026-12-15
volume_pages: "22, 1707–1719 (2025)"
doi: "10.1038/s41592-025-02723-1"
url: "https://www.nature.com/articles/s41592-025-02723-1"
code:
  - "https://github.com/jishnu-lab/SWING"
  - "Zenodo: https://doi.org/10.5281/zenodo.14934459"
status: RESEARCHED
evidence_role: primary-research
license_access: "CC BY-NC-ND 4.0 article license reported by publisher; do not distribute adapted article material. Check code and Zenodo licenses separately."
related_source: EKTA-SRC-000012
---
# SWING — Primary Research Source Record

## Research question and method
SWING is an interaction language model designed to encode pairwise biochemical information between interacting protein or peptide sequences. It uses sliding windows, ordinal encodings of amino-acid property differences and Doc2Vec-derived interaction embeddings, followed by supervised prediction models.

## Reported applications
The authors evaluate peptide–MHC class I and class II interactions, cross-class and cross-species prediction, and prediction of protein–protein interaction disruption by missense variants. The paper reports zero-shot and transfer-learning results in several evaluated contexts.

## Data and code
- Datasets, code and documentation: https://github.com/jishnu-lab/SWING.
- Stable release: Zenodo DOI 10.5281/zenodo.14934459.

## Appraisal and limitations
- Evidence role: original research article; performance claims are author-reported.
- Prediction results are specific to the selected alleles, training/validation splits, negative sampling and tasks.
- Cross-context performance does not establish clinical diagnostic utility or experimental binding.
- EKTA has not independently reproduced the benchmark.
- Article license is CC BY-NC-ND 4.0; code/data licenses must be evaluated independently.

## EKTA extraction targets
1. Interaction vocabulary construction and amino-acid property encoding.
2. Sliding-window length and context-selection rules.
3. Doc2Vec embedding and downstream model configuration.
4. Train/test separation by allele, species and interaction family.
5. AUROC, calibration, uncertainty and negative-set design.
6. Comparison with protein-language-model embeddings and domain-specific baselines.

## Status
- Article identity, architecture summary, code and data pointers: RESEARCHED.
- Full benchmark table and supplementary extraction: NOT RUN.
- Independent reproduction: NOT RUN.
