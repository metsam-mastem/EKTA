---
id: EKTA-SRC-000030
title: "InterPLM: discovering interpretable features in protein language models via sparse autoencoders"
source_type: original-research-article
publisher: "Nature Methods"
authors: "Elana Simon and James Zou"
published: 2025-09-29
accessed: 2026-12-15
volume_pages: "22, 2107–2117 (2025)"
doi: "10.1038/s41592-025-02836-7"
url: "https://www.nature.com/articles/s41592-025-02836-7"
code:
  - "https://github.com/ElanaPearl/InterPLM"
weights:
  - "https://huggingface.co/Elana/InterPLM"
visualization:
  - "https://InterPLM.ai"
status: RESEARCHED
evidence_role: primary-research
license_access: "Article access and reuse terms vary; code and model-weight licenses require separate review."
related_source: EKTA-SRC-000012
---
# InterPLM — Primary Research Source Record

## Research question and method
InterPLM investigates how protein language models encode biological concepts. The authors train sparse autoencoders on ESM-2 embeddings to extract interpretable features and compare those features with individual model neurons. They also use large language models to generate and validate descriptions of feature activation patterns.

## Reported findings and applications
The authors report thousands of features associated with biological concepts such as binding sites, structural motifs and functional domains. They describe applications to identifying missing protein-database annotations and steering sequence generation.

## Data and software
- Public protein sequences: UniRef50 and Swiss-Prot.
- Protein structures: AlphaFold Database, version 4, isoform 1 as described by the authors.
- Code and analysis tools: https://github.com/ElanaPearl/InterPLM.
- Sparse-autoencoder weights: https://huggingface.co/Elana/InterPLM.
- Per-layer results and interactive visualization: https://InterPLM.ai.

## Appraisal and limitations
- Evidence role: original research article; findings are author-reported.
- Sparse-autoencoder features are learned representations, not automatically unique biological mechanisms or validated annotations.
- Automated language-model descriptions require independent biological and statistical validation.
- Feature stability, dictionary completeness, polysemanticity, model-scale effects and steering side effects require separate evaluation.
- EKTA has not reproduced feature extraction or biological validation.

## EKTA extraction targets
1. ESM-2 model versions and embedding layers.
2. Sparse-autoencoder architecture, sparsity and dictionary size.
3. Feature interpretability and annotation metrics.
4. LLM-based feature-description and validation protocol.
5. Missing-annotation discovery and sequence-steering tests.
6. Model weights, dataset provenance and license compatibility.

## Status
- Article identity, method summary, data/code/weights and visualization pointers: RESEARCHED.
- Full supplementary extraction and quantitative metric normalization: NOT RUN.
- Independent reproduction: NOT RUN.
