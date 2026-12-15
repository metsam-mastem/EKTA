---
id: EKTA-SRC-000017
title: "Scalable spatial single-cell transcriptomics and translatomics in 3D thick tissue blocks"
source_type: original-research-article
publisher: "Nature Methods"
authors: "X. Sui et al."
published: 2025-12-10
accessed: 2026-12-15
volume_pages: "22, 2574–2584 (2025)"
doi: "10.1038/s41592-025-02867-0"
url: "https://www.nature.com/articles/s41592-025-02867-0"
data:
  - "Zenodo: https://doi.org/10.5281/zenodo.16783354"
  - "Broad Single Cell Portal: SCP1830 (mouse brain atlas used)"
  - "GEO: GSE144240 (human cutaneous squamous cell carcinoma reference)"
code:
  - "Zenodo: https://doi.org/10.5281/zenodo.16783354"
software_environment:
  - "MATLAB R2023b"
  - "Python 3.8"
  - "R 4.2.1"
status: RESEARCHED
evidence_role: primary-research
license_access: "Verify article license and Zenodo artifact license separately before reuse."
related_source: EKTA-SRC-000012
---
# Deep-STARmap and Deep-RIBOmap — Primary Research Source Record

## Research question and method
The study presents Deep-STARmap and Deep-RIBOmap for three-dimensional in situ quantification of gene transcripts and translation activity in thick tissue blocks. The authors report profiling within 60–200 micrometre tissue blocks, using scalable probe synthesis, hydrogel embedding, probe anchoring and cDNA crosslinking.

## Reported applications
- Deep-STARmap combined with multicolour fluorescent-protein imaging for molecular cell typing and neuronal morphology tracing in mouse brain.
- Spatial transcriptomic and translatomic profiling in thick mouse-brain tissue.
- Spatial analysis of tumour–immune interactions in human cutaneous squamous cell carcinoma tissue.

The paper reports thousands of transcripts and translation activities in situ; the exact panel sizes and quality metrics require figure/table extraction.

## Data and software
- Sequencing datasets: Zenodo DOI 10.5281/zenodo.16783354.
- Mouse brain reference atlas: Broad Single Cell Portal SCP1830.
- Human cSCC reference dataset: GEO GSE144240.
- Processing tools and code are deposited with the Zenodo record.
- Reported software environment: MATLAB R2023b, Python 3.8 and R 4.2.1.

## Appraisal and limitations
- Evidence role: original research article; findings are author-reported.
- The demonstrated thickness range and tissue types are bounded by the reported experiments; they are not universal performance guarantees.
- Thick-tissue penetration, probe access, optical attenuation, segmentation and registration are critical validation dimensions.
- EKTA has not reproduced the wet-lab method or computational pipeline.
- Confirm the exact license for the Zenodo dataset/code and for any third-party images separately.

## EKTA extraction targets
1. Probe design and synthesis.
2. Hydrogel embedding and anchoring chemistry.
3. Tissue thickness versus signal and detection performance.
4. Transcript versus translation measurement semantics.
5. Optical acquisition, image registration and 3D reconstruction.
6. Reproducible environment and deposited processing code.

## Status
- Article identity, abstract-level methods, data and software pointers: RESEARCHED.
- Full protocol and supplementary extraction: NOT RUN.
- Independent reproduction: NOT RUN.
