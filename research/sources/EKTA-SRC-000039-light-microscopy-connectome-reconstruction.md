---
id: EKTA-SRC-000039
title: "Reconstruction of a connectome of single neurons in mouse brains by cross-validating multi-scale multi-modality data"
source_type: original-research-resource-article
publisher: "Nature Methods"
authors: "Feng Xiong, Lijuan Liu and Hanchuan Peng"
published: 2025-08-26
accessed: 2026-12-15
volume_pages: "22, 2670–2683 (2025)"
doi: "10.1038/s41592-025-02784-2"
url: "https://www.nature.com/articles/s41592-025-02784-2"
data:
  - "Zenodo: https://doi.org/10.5281/zenodo.10677899"
code:
  - "Zenodo: https://doi.org/10.5281/zenodo.10677899"
status: RESEARCHED
evidence_role: primary-research-resource
license_access: "Article open access; code/scripts are reported under MIT. Dataset licensing must be checked separately. Verify the exact Zenodo artifact version."
related_source: EKTA-SRC-000033
---
# Light-Microscopy-Based Connectome Reconstruction — Primary Research Source Record

## Research question and method
The study presents a scalable approach to infer single-neuron connectivity across the whole mouse brain using two complementary representations:
- **Arbor-net:** probabilistic pairing of axonal and dendritic arbors.
- **Bouton-net:** probabilistic pairing of predicted axonal boutons with dendritic morphologies.

Neuronal morphologies are registered to the Allen Brain Atlas coordinate system and cross-validated against other modalities and gene-expression information.

## Reported scale
- 20,247 neurons registered to the Allen Brain Atlas in the arbor-net workflow.
- 1,877 fully reconstructed neurons used for bouton-net analysis.
- Approximately 2.57 million predicted axonal boutons.
- The authors report 12,926 potential arbor connections and 4,909 bouton-based connections within the fully reconstructed subset.

These are inferred potential connections, not a complete synapse-level ground-truth connectome.

## Data and software
- Dataset, connectomes, analysis and code: Zenodo DOI 10.5281/zenodo.10677899.
- Spatial registration uses the Allen Common Coordinate Framework and mBrainAligner as described by the authors.

## Appraisal and limitations
- Evidence role: original research resource; inferred connectivity is author-reported.
- Arbor/bouton proximity is a probabilistic indicator, not direct proof of a synapse.
- The study notes the lack of comprehensive whole-brain synaptic ground truth and uses cross-modal/gene-coexpression evidence for validation.
- Cross-validation with gene co-expression does not establish causal connectivity or functional signal transmission.
- EKTA has not independently reproduced the connectome inference.

## EKTA extraction targets
1. Arbor-net and bouton-net mathematical definitions.
2. Allen atlas registration and coordinate transforms.
3. Probabilistic edge scores and thresholding.
4. Cross-modal validation and uncertainty.
5. Gene co-expression and anatomical module comparisons.
6. Comparison with EM and functional-connectomics datasets.

## Status
- Article identity, method summary, reported scales and Zenodo pointer: RESEARCHED.
- Full metric and supplementary extraction: NOT RUN.
- Independent reproduction: NOT RUN.
