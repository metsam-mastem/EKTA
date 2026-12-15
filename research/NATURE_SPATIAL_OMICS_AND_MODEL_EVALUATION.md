# Nature Methods: Spatial Omics, Foundation Models and Benchmark Discipline

**Status:** RESEARCHED — literature-level synthesis  
**Access date:** 2026-12-15  
**Primary records:** EKTA-SRC-000016 through EKTA-SRC-000021  
**Discovery record:** EKTA-SRC-000012

## 1. Scope

This synthesis follows selected references highlighted by the Nature Methods 2025 year-in-review editorial. It covers spatial multi-omics, three-dimensional tissue profiling, integration of molecular and mechanical signals, spatial foundation models and model benchmarking. It is not a systematic review or independent replication.

## 2. Comparative matrix

| Research object | Main contribution | Modalities / architecture | Reported scale or resource | Data/code |
|---|---|---|---|---|
| Spatial-Mux-seq | Spatially resolved five-modality tissue profiling | Two histone marks, chromatin accessibility, transcriptome and proteins | Mouse embryo and brain demonstrations | GEO GSE263333; GitHub; Zenodo |
| Deep-STARmap / Deep-RIBOmap | 3D in situ transcript and translation profiling in thick tissue | Transcriptomics and translatomics in 60–200 μm tissue blocks | Mouse brain and human skin cancer demonstrations | Zenodo 10.5281/zenodo.16783354 |
| Spatial mechano-transcriptomics | Joint analysis of gene expression, morphology and mechanical state | Segmentation, force inference, spatial statistics | E8.5 mouse embryo seqFISH datasets | Zenodo data and code records |
| Nicheformer | Transformer foundation model with spatial context | Dissociated single-cell + spatial transcriptomics | SpatialCorpus-110M: over 110 million cells across 73 tissues; reported pretraining on 12 A100 40 GB GPUs | Hugging Face dataset; GitHub |
| Novae | Graph foundation model for spatial transcriptomics | Cell-context graph representation | Nearly 30 million cells across 18 tissues | Hugging Face dataset; GitHub; Zenodo |
| Linear-baseline perturbation benchmark | Tests complex models against simple baselines | Five foundation models, two other deep models and simple baselines | Specific single/double perturbation prediction tasks | GitHub; Zenodo archive referenced by article |

Reported scales and compute configurations are study-specific. They are not directly comparable or guaranteed to transfer to other datasets, instruments or hardware.

## 3. Method-level findings

### 3.1 Spatial-Mux-seq: cross-modal tissue measurement

Spatial-Mux-seq extends tissue profiling beyond one or two molecular modalities by combining histone modifications, chromatin accessibility, RNA and protein measurements in spatial context.

Key engineering issue: each modality has distinct measurement characteristics. Integration requires explicit spatial registration, assay-specific quality control, uncertainty and missingness handling. A single merged feature matrix must not erase the modality and provenance of each observation.

### 3.2 Deep-STARmap and Deep-RIBOmap: 3D thick-tissue profiling

The methods extend spatial measurement into thick tissue blocks, with reported 60–200 μm samples. The distinction between transcript abundance and translation activity is important: RNA presence is not identical to protein synthesis or functional output.

Key engineering issue: volumetric reconstruction requires calibration of depth-dependent signal, optical attenuation, probe access, registration and segmentation. Reported tissue thickness must be paired with detection sensitivity and spatial-resolution metrics.

### 3.3 Spatial mechano-transcriptomics: physical state plus molecular state

The framework links cell segmentation and morphometrics with mechanical-force inference and spatially adjusted statistical analysis. It estimates properties such as junctional tension and intracellular pressure, then studies their associations with gene-expression patterns.

Key engineering issue: inferred mechanical quantities depend on geometry, segmentation quality and physical-model assumptions. Spatial association is not proof of causal direction. The article's CC BY-NC-ND license also constrains reuse of adapted article material; code/data licenses require separate review.

### 3.4 Nicheformer: transformer-based spatial representation

Nicheformer learns representations from dissociated and spatial transcriptomics data. The authors report SpatialCorpus-110M with over 110 million cells across 73 tissues, including over 53 million spatially resolved cells. The reported pretraining setup used 12 NVIDIA A100 40 GB GPUs for approximately 10 days.

Key engineering issue: distinguish pretraining compute from inference requirements. Assess dataset composition, tissue and assay coverage, leakage, domain transfer and the benefit of spatial context against simpler models.

### 3.5 Novae: graph-based spatial representation

Novae models cells in spatial context using a graph-based foundation-model approach. The authors report training on nearly 30 million cells across 18 tissues and describe zero-shot spatial-domain inference across multiple panels, tissues and technologies, alongside batch correction and hierarchical spatial-domain construction.

Key engineering issue: graph construction is part of the model's semantics. Evaluate node/edge definitions, spatial neighborhoods, batch correction, biological-signal preservation and hierarchy stability.

### 3.6 Simple baselines as a mandatory benchmark control

A Nature Methods Brief Communication compared five foundation models and two other deep-learning models with simple baselines for single- and double-gene perturbation response prediction. None of the evaluated advanced models outperformed the baselines on the tasks examined.

This is not a universal rejection of foundation models. It is direct evidence that model complexity must be justified by matched, task-specific evaluation.

## 4. Cross-domain engineering patterns for EKTA

These patterns are abstractions for software, data and engineering systems; they are not claims that biological methods can be transplanted directly.

- **Spatially Registered Multimodal Data:** bind observations from different sensors or modalities to a shared coordinate frame while preserving each modality's schema.
- **Volumetric Measurement Pipeline:** represent 3D acquisition, calibration, registration, segmentation and reconstruction as explicit stages with uncertainty propagation.
- **Physics-Informed Data Fusion:** combine observed data with interpretable physical constraints; expose assumptions and sensitivity to geometry/model error.
- **Graph-Context Representation:** represent entities and their local relationships as typed nodes and edges; version graph construction and neighborhood rules.
- **Hierarchical Domain Segmentation:** support nested regions or clusters while measuring stability and the risk of over-segmentation.
- **Baseline-First Model Evaluation:** compare complex models against trivial, statistical and established domain baselines using identical splits and metrics.
- **Compute-Aware Model Selection:** track pretraining, fine-tuning and inference separately, including hardware, memory, energy, latency and total cost.
- **Provenance-Preserving Feature Fusion:** retain source, modality, preprocessing, coordinate system, calibration and confidence for every derived feature.

## 5. EKTA evaluation requirements

For every spatial or foundation-model record, capture:
1. Data provenance, access conditions and license.
2. Assay/instrument or model architecture and exact version.
3. Coordinate system, resolution, segmentation and registration method where applicable.
4. Training, validation and test split definitions.
5. Baselines, metrics, uncertainty and statistical tests.
6. Hardware, runtime, memory and energy requirements.
7. Domain shift, batch effects, missing modalities and failure modes.
8. Independent reproduction and external validation status.

For model benchmarks, prohibit claims of superiority unless the comparison uses equivalent datasets, splits, metrics and resource accounting. Include simple baselines and report negative or null results.

## 6. Evidence gaps

- No matched head-to-head comparison across the six studies has been performed.
- No EKTA reproduction has been performed.
- Full supplementary tables, protocols, model cards, data dictionaries and repository revisions have not been pinned.
- Quantitative performance values require extraction from figures/tables and consistent metric definitions.
- Compute estimates for inference and deployment remain NOT RUN.
- Licensing for code, weights, datasets and third-party assets must be reviewed independently.

## 7. Next extraction tasks

1. Extract the exact assay/probe and 3D imaging protocols for Spatial-Mux-seq and Deep-STARmap/Deep-RIBOmap.
2. Normalize spatial resolution, tissue thickness, gene/protein panel size, sensitivity and detection metrics.
3. Extract the spatial force-inference equations, segmentation constraints and statistical model from the mechano-transcriptomics paper.
4. Pin Nicheformer and Novae model, code and dataset revisions; profile inference hardware separately from pretraining.
5. Reconstruct the perturbation-prediction benchmark splits and baseline definitions.
6. Map reusable patterns to existing EKTA concept IDs before minting canonical concepts or relations.

## 8. Source map

- Spatial-Mux-seq: https://doi.org/10.1038/s41592-024-02576-0
- Deep-STARmap / Deep-RIBOmap: https://doi.org/10.1038/s41592-025-02867-0
- Spatial mechano-transcriptomics: https://doi.org/10.1038/s41592-025-02618-1
- Nicheformer: https://doi.org/10.1038/s41592-025-02814-z
- Novae: https://doi.org/10.1038/s41592-025-02899-6
- Linear-baseline perturbation benchmark: https://doi.org/10.1038/s41592-025-02772-6
- Nature Methods year-in-review: https://doi.org/10.1038/s41592-025-02997-5
