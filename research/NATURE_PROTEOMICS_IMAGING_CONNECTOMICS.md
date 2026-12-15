# Nature Methods: Proteomics, Imaging Chemistry and Connectomics

**Status:** RESEARCHED — literature-level synthesis  
**Access date:** 2026-12-15  
**Primary records:** EKTA-SRC-000022 through EKTA-SRC-000029  
**Discovery record:** EKTA-SRC-000012

## 1. Scope

This synthesis covers selected Nature Methods 2025 research highlighted in the journal's year-in-review editorial: single-cell proteomics, protein-interaction modeling, fluorescent probes, plant cell-wall imaging, brain ultrastructure tomography and functional-connectivity benchmarking. It is not a systematic review or independent replication.

## 2. Comparative matrix

| Study | Domain | Technical contribution | Reported evidence/resources |
|---|---|---|---|
| Chip-Tip | Single-cell proteomics | Low-loss sample preparation + label-free DIA mass spectrometry | >5,000 proteins and 40,000 peptides in individual HeLa cells in reported experiments; up to 120 samples/day |
| Orbitrap Astral ultra-low-input workflow | Single-cell proteomics | Optimized LC-MS acquisition and analysis | Up to >5,300 protein groups from individual A549 cells; PRIDE PXD049412 |
| SWING | Protein interaction modeling | Biochemical pairwise encoding + interaction language model | pMHC class I/II and missense-variant interaction tasks; GitHub/Zenodo |
| BriDyes | Imaging chemistry | Bridged bicyclic auxochromes for rhodamine-like fluorophores | Reported brightness, solubility, tunable permeability and resistance to photobleaching/photoblueing |
| CarboTag | Plant imaging chemistry | Pyridine-boronic-acid targeting motif for cell-wall cargo delivery | Multicolour probes and functional reporters for porosity, pH and ROS |
| mScarlet3-H | Fluorescent proteins | Stable monomeric red fluorescent protein | Reported 1.5 Å structure, robust imaging and rapid tissue clearing |
| X-ray tomography | Connectomics / ultrastructure | Ptychographic and synchrotron X-ray tomography | 3D brain tissue datasets, annotations and reconstruction code |
| Functional-connectivity benchmark | Network neuroscience | Benchmark of 239 pairwise interaction statistics | Multiple network criteria and sensitivity analyses across fMRI datasets |

All numeric performance statements are study-specific. Do not compare unlike assay types, input materials, instruments or endpoints as if they were measured under common conditions.

## 3. Method-level findings

### 3.1 Single-cell proteomics: sample loss and measurement depth

Chip-Tip and the Orbitrap Astral workflow illustrate two complementary bottlenecks in single-cell proteomics:
- **Sample preparation loss:** adsorption, transfer, evaporation and low-input handling can remove a substantial fraction of analyte.
- **Analytical sensitivity and throughput:** LC gradients, ion transmission, acquisition speed and data-analysis choices determine coverage and quantitative reliability.

Protein counts alone do not describe method quality. A valid comparison must include input amount, cell type and size, peptides/protein groups, FDR, missingness, CV, fold-change accuracy, samples/day and instrument configuration. The papers also show that a large identification count can coexist with abundance-dependent uncertainty.

### 3.2 SWING: interaction-aware representation

SWING constructs an interaction-specific representation from biochemical differences between paired sequence windows, rather than relying only on independently aggregated protein embeddings. Its evaluation across pMHC classes, species and missense-variant tasks is a useful case study in task-specific model design.

The transferable principle is not that one model solves all molecular interactions; it is that representation design should encode the structure of the target relation and be evaluated on held-out interaction contexts.

### 3.3 BriDyes and mScarlet3-H: probe performance is multidimensional

BriDyes and mScarlet3-H address complementary imaging constraints. Organic dyes can be tuned for brightness, solubility, cell permeability and photostability; fluorescent proteins provide genetically encoded labels with distinct maturation, brightness, stability and spectral characteristics.

A probe-selection record must keep separate:
- excitation/emission spectra and spectral overlap;
- extinction coefficient and quantum yield;
- brightness under actual acquisition conditions;
- photobleaching and photobleaching lifetime;
- phototoxicity and photoconversion/photoblueing;
- pH, temperature and chemical stability;
- labeling specificity, conjugation efficiency and cellular compatibility.

Patent disclosures and commercial availability are provenance/IP fields, not proof of freedom to operate.

### 3.4 CarboTag: modular chemical targeting

CarboTag uses a pyridine-boronic-acid motif to direct attached cargo to plant cell walls. The article demonstrates a modular approach to fluorescent labels and functional reporters. The engineering pattern is a target-recognition module decoupled from a replaceable payload, with chemistry and environmental conditions determining compatibility.

This is a research pattern, not a general claim that boronic-acid targeting works for arbitrary tissues, surfaces or payloads.

### 3.5 X-ray tomography: nondestructive volumetric measurement

The X-ray tomography study explores tissue-penetrating 3D imaging as a complement to serial-section electron microscopy. Its value for EKTA lies in the acquisition/reconstruction chain: sample embedding, beamline/instrument geometry, ptychographic reconstruction, dose management, segmentation and cross-modal comparison.

X-ray and electron microscopy differ in contrast, resolution, penetration and sample preparation. They should be represented as complementary modalities, not collapsed into a single "best" imaging method.

### 3.6 InterPLM: model features are hypotheses requiring validation

InterPLM applies sparse autoencoders to ESM-2 embeddings to extract features associated with protein binding sites, structural motifs and functional domains. It also explores automated feature descriptions and applications to missing-annotation discovery and sequence steering.

Key engineering issue: an interpretable feature description is not itself proof of a biological mechanism. Validate feature activation against independent annotations, structural/functional assays and out-of-distribution examples; preserve model version, SAE dictionary and feature provenance.

### 3.7 Rhobo6: broad glycan-based ECM labeling

Rhobo6 is a cell-impermeable small-molecule fluorophore that reversibly binds glycans and increases fluorescence with a spectral shift. The authors report broad recognition across a glycan array and wash-free ECM imaging.

Key engineering issue: broad glycan affinity provides an ECM-rich signal, not molecule-specific identification. Probe performance depends on pH, tissue access, glycan density and membrane integrity. This differs from CarboTag, which uses a pyridine-boronic-acid targeting motif for plant cell-wall cargo delivery.

### 3.8 mScarlet3-S2: photostability under demanding 3D imaging

mScarlet3-S2 is an engineered monomeric red fluorescent protein with reported improvement in photostability relative to mScarlet3 and demonstrated dual-colour 3D STED and time-lapse 3D SIM use.

Key engineering issue: photostability, brightness, maturation, quantum yield and phototoxicity are separate design objectives. The paper reports a brightness trade-off, so a maximum photostability score does not imply optimal performance for every expression level or microscope.

### 3.9 Functional connectivity: no universal statistic

The functional-connectivity analysis benchmarks 239 pairwise statistics and shows that network structure depends materially on the selected statistic. Correlation is not automatically the correct measure for every neurophysiological mechanism or research question.

For EKTA's graph, vector and signal atlases, this is a strong methodological warning: the chosen edge weight or interaction function defines the network being analyzed. Metric choice, assumptions and sensitivity analyses must be explicit.

## 4. Cross-domain engineering patterns

These are abstract patterns for EKTA's knowledge graph, software, hardware and research workflows.

- **Low-Loss Measurement Chain:** track material/energy/information loss at every transfer stage; quantify recovery and uncertainty.
- **Measurement-Throughput Trade-off:** optimize acquisition rate subject to sensitivity, precision, FDR and resource constraints.
- **Relation-Aware Representation:** encode the interaction between entities, not only isolated entity features.
- **Modular Target–Payload Architecture:** separate recognition/targeting from the functional payload, while recording compatibility constraints.
- **Probe Qualification Matrix:** compare optical, chemical, thermal, biological and operational properties independently.
- **Nondestructive 3D Acquisition:** preserve specimen state where possible and model acquisition dose, reconstruction and annotation provenance.
- **Metric-Defined Graph Semantics:** treat edge construction and weight definition as part of the graph model, not an arbitrary preprocessing choice.
- **Patent and License Provenance:** track patent applications, authorship interests, code licenses, dataset licenses and article licenses separately.

## 5. EKTA validation requirements

For proteomics:
1. Input material and cell-size distribution.
2. Sample-preparation loss and recovery.
3. Instrument, column, gradient and acquisition configuration.
4. Protein/peptide identification counts, FDR and search strategy.
5. Quantitative accuracy, precision, CV and missingness.
6. Throughput, runtime, consumables and per-sample cost.

For imaging probes:
1. Chemical structure, synthesis and conjugation.
2. Spectral properties, brightness and photostability.
3. Cell/tissue targeting, specificity and toxicity.
4. Imaging modality, illumination and sample conditions.
5. Patent, material-transfer and commercial-use constraints.

For connectomics and network neuroscience:
1. Voxel size, spatial resolution, contrast and acquisition dose.
2. Reconstruction software and exact version.
3. Segmentation model and annotation provenance.
4. Coordinate transforms and cross-modal registration.
5. Edge-statistic definition, graph thresholding and sensitivity.
6. Independent validation and cross-dataset generalization.

## 6. Evidence gaps

- No common benchmark across Chip-Tip and the Astral workflow has been run by EKTA.
- No probe synthesis, cell imaging or photophysical replication has been performed.
- Patent landscape and freedom-to-operate analysis have not been performed.
- X-ray tomography datasets and reconstruction have not been independently reproduced.
- The 239-statistic functional-connectivity benchmark has not been recomputed by EKTA.
- Full supplementary protocols and exact software/data revisions are not yet pinned for every record.

## 7. Next extraction tasks

1. Normalize the two single-cell proteomics studies using a shared metric dictionary and compare only overlapping endpoints.
2. Extract SWING training splits, interaction classes, negative sampling and external test sets.
3. Build a fluorophore property matrix for BriDyes, mScarlet3-H and other 2025 probe papers.
4. Map CarboTag chemistry and functional reporters to the existing chemistry/materials/imaging concepts.
5. Extract X-ray tomography acquisition and reconstruction parameters; compare with EM and other tomography workflows.
6. Extract all 239 functional-connectivity statistics and map them to EKTA's graph, signal and network-measure taxonomies.
7. Perform separate patent, code-license, data-license and material-transfer reviews before any reuse or productization.

## 8. Source map

- Chip-Tip: https://doi.org/10.1038/s41592-024-02558-2
- Orbitrap Astral single-cell proteomics: https://doi.org/10.1038/s41592-024-02559-1
- SWING: https://doi.org/10.1038/s41592-025-02723-1
- BriDyes: https://doi.org/10.1038/s41592-025-02693-4
- CarboTag: https://doi.org/10.1038/s41592-025-02677-4
- X-ray tomography: https://doi.org/10.1038/s41592-025-02891-0
- Functional connectivity: https://doi.org/10.1038/s41592-025-02704-4
- mScarlet3-H: https://doi.org/10.1038/s41592-025-02676-5
- InterPLM: https://doi.org/10.1038/s41592-025-02836-7
- Rhobo6: https://doi.org/10.1038/s41592-024-02590-2
- mScarlet3-S2: https://doi.org/10.1038/s41592-025-02962-2
- Nature Methods year-in-review: https://doi.org/10.1038/s41592-025-02997-5
