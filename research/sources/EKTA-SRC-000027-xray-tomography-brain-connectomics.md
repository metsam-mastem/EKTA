---
id: EKTA-SRC-000027
title: "Nondestructive X-ray tomography of brain tissue ultrastructure"
source_type: original-research-article
publisher: "Nature Methods"
authors: "Carles Bosch et al."
published: 2025-11-27
accessed: 2026-12-15
volume_pages: "22, 2631–2638 (2025)"
doi: "10.1038/s41592-025-02891-0"
url: "https://www.nature.com/articles/s41592-025-02891-0"
data:
  - "Zenodo: https://doi.org/10.5281/zenodo.16362800"
  - "3D datasets and annotations: https://github.com/cboschp/ptychoStainedTissue"
code:
  - "https://github.com/cboschp/ptychoStainedTissue"
  - "Ptychography reconstruction software: https://www.psi.ch/en/sls/csaxs/software"
status: RESEARCHED
evidence_role: primary-research
license_access: "Article CC BY 4.0; analysis repository MIT. Ptychography reconstruction code has a separate license; check each asset."
related_source: EKTA-SRC-000012
---
# Nondestructive X-ray Tomography of Brain Tissue — Primary Research Source Record

## Research question and method
The study investigates X-ray tomography approaches for imaging brain tissue ultrastructure with less destructive sample preparation than conventional serial-section workflows. It describes ptychographic X-ray computed tomography (PXCT) and related synchrotron X-ray tomography methods, with optimized embedding, acquisition and reconstruction.

## Reported capability
The authors report 3D tissue datasets and annotations for ultrastructural analysis, comparing X-ray-based imaging with focused-ion-beam scanning electron microscopy (FIB–SEM) segmentation. The article reports a 28 nm isotropic voxel size for one PXCT dataset and discusses resolution and reconstruction constraints.

## Data and code
- Supplementary metadata: Zenodo DOI 10.5281/zenodo.16362800.
- 3D datasets and annotations: https://github.com/cboschp/ptychoStainedTissue.
- Analysis code: MIT-licensed GitHub repository above.
- Ptychography reconstruction code: PSI cSAXS software page, with a separate license.

## Appraisal and limitations
- Evidence role: original research article; findings are author-reported.
- X-ray penetration and resolution depend on source brilliance, sample preparation, resin composition, dose, reconstruction and imaging geometry.
- X-ray tomography and electron microscopy provide different contrast and resolution characteristics; they should be treated as complementary modalities, not interchangeable.
- Manual and automated segmentation provenance must be recorded separately.
- One author is founder and owner of ariadne.ai ag; retain this competing-interest disclosure.
- EKTA has not reproduced acquisition or reconstruction.

## EKTA extraction targets
1. X-ray source and ptychographic acquisition configuration.
2. Resin/embedding formulation and radiation-dose constraints.
3. Voxel size, spatial resolution and contrast metrics.
4. Reconstruction software and version.
5. Segmentation model provenance and annotation quality.
6. Cross-modality registration and comparison against FIB–SEM.

## Status
- Article identity, method summary, data/code pointers, licenses and competing-interest note: RESEARCHED.
- Full methods and supplementary extraction: NOT RUN.
- Independent reproduction: NOT RUN.
