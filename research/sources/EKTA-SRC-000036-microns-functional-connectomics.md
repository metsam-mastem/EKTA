---
id: EKTA-SRC-000036
title: "Functional connectomics spanning multiple areas of mouse visual cortex"
source_type: original-research-resource-article
publisher: "Nature"
authors: "The MICrONS Consortium"
published: 2025-04-09
accessed: 2026-12-15
volume_pages: "640, 435–447 (2025)"
doi: "10.1038/s41586-025-08790-w"
url: "https://www.nature.com/articles/s41586-025-08790-w"
data:
  - "MICrONS Explorer: https://www.microns-explorer.org/"
  - "DANDI: https://dandiarchive.org/dandiset/000402"
status: RESEARCHED
evidence_role: primary-research-resource
license_access: "Dataset components and cloud resources have their own usage terms; review the MICrONS Explorer citation and access guidance."
related_source: EKTA-SRC-000033
---
# MICrONS Functional Connectomics — Primary Research Resource Record

## Research question and method
The MICrONS project combines in vivo functional calcium imaging with postmortem electron-microscopy reconstruction of the same mouse visual-cortex volume. The dataset links neural response properties to reconstructed cellular morphology and synaptic connectivity.

## Reported scale
- Functional calcium imaging of approximately 75,000 neurons across primary and higher visual areas in an awake mouse.
- EM reconstruction containing more than 200,000 cells and approximately 0.5 billion synapses.
- Functional, structural, stimulus, behavioural and annotation layers are co-registered within a common resource.

## Data access
- Interactive exploration: https://www.microns-explorer.org/.
- Functional dataset: DANDI dandiset 000402.
- Cloud-hosted EM and segmentation data are accessible through the MICrONS Explorer and associated open-source Python clients.

## Appraisal and limitations
- Evidence role: primary research resource; measurements and reconstruction are author-reported.
- The flagship dataset derives from one mouse; population-level generalization requires additional animals.
- Proofreading is ongoing and completeness varies by neuron and subvolume. A proofread subset must not be confused with a fully proofread volume.
- Functional imaging and EM registration are separate measurement/processing stages with their own uncertainty.
- The resource contains sensitive, high-dimensional biological data; preserve provenance and dataset terms.
- EKTA has not independently reproduced acquisition, registration or reconstruction.

## EKTA extraction targets
1. Functional imaging acquisition and stimulus metadata.
2. EM preparation, imaging, alignment and reconstruction pipeline.
3. Registration between in vivo functional and ex vivo structural data.
4. Proofreading completeness, edit history and uncertainty.
5. DataJoint, NWB, DANDI and cloud-access interfaces.
6. Cell/synapse annotations and stable version identifiers.

## Status
- Article identity, scale, resource access and limitations: RESEARCHED.
- Full data schema and access/version pinning: NOT RUN.
- Independent reproduction: NOT RUN.
