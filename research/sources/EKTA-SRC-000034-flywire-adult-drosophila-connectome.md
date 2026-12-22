---
id: EKTA-SRC-000034
title: "Neuronal wiring diagram of an adult brain"
source_type: original-research-article
publisher: "Nature"
authors: "Sven Dorkenwald et al."
published: 2024-10-02
accessed: 2026-12-15
volume_pages: "634, 124–138 (2024)"
doi: "10.1038/s41586-024-07558-y"
url: "https://www.nature.com/articles/s41586-024-07558-y"
data:
  - "FlyWire Codex: https://codex.flywire.ai/"
  - "Zenodo connectivity dump: https://doi.org/10.5281/zenodo.10676866"
  - "Zenodo flow calculations: https://doi.org/10.5281/zenodo.12588557"
code:
  - "https://github.com/seung-lab/FlyConnectome"
  - "https://github.com/CAVEconnectome"
  - "https://github.com/murthylab/codex"
status: RESEARCHED
evidence_role: primary-research
license_access: "Article and dataset components have separate terms; a public FlyWire v783 release is reported under CC BY-NC 4.0. Verify version-specific licenses before reuse."
related_source: EKTA-SRC-000033
---
# FlyWire Adult Drosophila Connectome — Primary Research Source Record

## Research question and method
The study presents a whole-brain neuronal wiring diagram of an adult female Drosophila melanogaster, generated from a whole-brain serial-section electron-microscopy volume, automated reconstruction, synapse detection and extensive proofreading/annotation.

## Reported scale
- 139,255 reconstructed neurons.
- Approximately 54.5 million chemical synapses.
- Brain-wide cell-class, cell-type, nerve, hemilineage and neurotransmitter-prediction annotations.
- The connectome is represented as a graph and made available through the FlyWire Connectome Data Explorer (Codex).

## Data and software
- Interactive and programmatic data access: https://codex.flywire.ai/.
- Connectivity data dump: Zenodo DOI 10.5281/zenodo.10676866.
- Flow calculations: Zenodo DOI 10.5281/zenodo.12588557.
- Programmatic access through CAVE and CloudVolume.
- Tutorials: https://github.com/seung-lab/FlyConnectome.
- CAVE platform code: https://github.com/CAVEconnectome.
- Codex interface: https://github.com/murthylab/codex.

## Appraisal and limitations
- Evidence role: original research article and large-scale reconstruction resource.
- This is one adult female fly brain; it is not a population-level species connectome.
- The article notes partial severing of the left lamina, affecting reconstruction accuracy for some neurons.
- Automated synapse detection inherits limitations from its ground-truth coverage, which was restricted to selected neuropils; some cell types have lower detection performance.
- Neuron proofreading, synapse detection and annotation have different confidence and completeness levels. Do not treat every edge as equally validated.
- EKTA has not independently reproduced the reconstruction.

## EKTA extraction targets
1. Imaging volume, sectioning and image-alignment parameters.
2. Segmentation and proofreading provenance.
3. Synapse detection model and ground-truth coverage.
4. Graph node/edge definitions and annotation hierarchy.
5. CAVE/CloudVolume APIs, data versions and access controls.
6. Dataset license and version-specific identifier stability.

## Status
- Article identity, reported scale, data/code portals and stated limitations: RESEARCHED.
- Full dataset schema and version pinning: NOT RUN.
- Independent reproduction: NOT RUN.
