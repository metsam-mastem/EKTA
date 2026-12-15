---
id: EKTA-SRC-000019
title: "Nicheformer: a foundation model for single-cell and spatial omics"
source_type: original-research-article
publisher: "Nature Methods"
authors: "Alejandro Tejada-Lapuerta et al."
published: 2025-10-30
accessed: 2026-12-15
volume_pages: "22, 2525–2538 (2025)"
doi: "10.1038/s41592-025-02814-z"
url: "https://www.nature.com/articles/s41592-025-02814-z"
code:
  - "https://github.com/theislab/nicheformer/"
data:
  - "Hugging Face: https://huggingface.co/datasets/theislab/SpatialCorpus-110M"
status: RESEARCHED
evidence_role: primary-research
license_access: "Exact model, dataset and article licenses must be reviewed separately; pretrained weights and source code may have distinct terms."
related_source: EKTA-SRC-000012
---
# Nicheformer — Primary Research Source Record

## Research question and model
Nicheformer is a transformer-based foundation model trained on human and mouse dissociated single-cell and targeted spatial transcriptomics data. The authors describe SpatialCorpus-110M, a curated collection exceeding 110 million cells across 73 tissues, including more than 53 million spatially resolved cells.

The model uses modality, organism and assay tokens to learn representations that include spatial context. Reported downstream tasks include spatial composition and spatial label prediction, with linear-probing and fine-tuning evaluations.

## Reported compute profile
The paper reports pretraining for approximately 10 days on three compute nodes, each with four NVIDIA A100 40 GB GPUs (12 GPUs total). This is a reported pretraining setup, not a minimum hardware requirement for inference or downstream use.

## Code and data
- Python package and tutorials: https://github.com/theislab/nicheformer/.
- Dataset collection and public dataset access: https://huggingface.co/datasets/theislab/SpatialCorpus-110M.
- Data preparation and download scripts are included in the repository.

## Appraisal and limitations
- Evidence role: original research article; performance claims are author-reported.
- Performance is task- and dataset-dependent; compare against PCA, scVI, other foundation models and simple baselines on the same splits and metrics.
- Training compute is substantial; inference and fine-tuning resource requirements must be measured separately.
- Dataset composition, tissue/organism coverage, assay representation, leakage risks and external-domain transfer require separate appraisal.
- EKTA has not reproduced pretraining or benchmark results.

## EKTA extraction targets
1. SpatialCorpus-110M provenance, licensing and deduplication.
2. Tokenization and modality/organism/assay encoding.
3. Pretraining objective, model size and training recipe.
4. Downstream benchmark splits, metrics and baselines.
5. Inference memory, latency and hardware profiles.
6. Model-weight and dataset license compatibility.

## Status
- Article identity, model summary, dataset and code pointers, reported pretraining compute: RESEARCHED.
- Full benchmark table and supplementary extraction: NOT RUN.
- Independent reproduction: NOT RUN.
