---
id: EKTA-SRC-000021
title: "Deep-learning-based gene perturbation effect prediction does not yet outperform simple linear baselines"
source_type: original-research-article
publisher: "Nature Methods"
authors: "Constantin Ahlmann-Eltze, Wolfgang Huber and Simon Anders"
published: 2025-08-04
accessed: 2026-12-15
volume_pages: "22, 1657–1661 (2025)"
doi: "10.1038/s41592-025-02772-6"
url: "https://www.nature.com/articles/s41592-025-02772-6"
code:
  - "https://github.com/const-ae/linear_perturbation_prediction-Paper"
status: RESEARCHED
evidence_role: primary-research
license_access: "Article reports CC BY 4.0; verify repository and Zenodo artifact terms separately."
related_source: EKTA-SRC-000012
---
# Foundation-Model Benchmarking Against Simple Baselines — Primary Research Source Record

## Research question and method
This Brief Communication compares five foundation models and two other deep-learning models against deliberately simple baselines for predicting transcriptome changes after single and double genetic perturbations.

## Reported result
The authors report that none of the evaluated deep-learning models outperformed the simple baselines on the prediction tasks studied. The paper argues for rigorous baseline selection and careful benchmarking before interpreting model complexity as improved predictive capability.

This result is bounded to the datasets, splits, tasks and metrics evaluated in the paper. It does not establish that deep learning or foundation models are generally ineffective.

## Code and reproducibility
- Analysis code and software-version details: https://github.com/const-ae/linear_perturbation_prediction-Paper.
- The article reports an associated Zenodo archive containing intermediate calculations used to reproduce figures; resolve and pin its exact DOI during supplementary extraction.

## Appraisal and limitations
- Evidence role: original research benchmark/Brief Communication.
- Interpretation is task-specific; other biological prediction tasks may have different results.
- Evaluation design, perturbation coverage, train/test separation, metrics and baseline definitions must be extracted before applying the conclusion elsewhere.
- EKTA has not independently reproduced the benchmark.

## EKTA engineering implication
Every model evaluation in EKTA should include:
1. A trivial or naive baseline.
2. A simple statistical baseline.
3. A domain-specific established baseline.
4. The proposed advanced model.
5. Matched data splits, leakage checks, compute budget and metrics.

## Status
- Article identity, abstract-level result and code pointer: RESEARCHED.
- Full benchmark tables and supplementary extraction: NOT RUN.
- Independent reproduction: NOT RUN.
