# Nature Methods 2025: Connectomics Method of the Year

**Status:** RESEARCHED — editorial and primary-source synthesis  
**Editorial source:** EKTA-SRC-000033  
**Primary sources:** EKTA-SRC-000027 and EKTA-SRC-000034 through EKTA-SRC-000039  
**Access date:** 2026-12-15

## 1. Scope

Nature Methods selected electron-microscopy-based connectomics as its 2025 Method of the Year. The editorial discusses whole-brain reconstruction, the FlyWire adult fly connectome, the MICrONS mouse cortex dataset, AI-assisted segmentation, proofreading, comparative connectomics and alternatives or complements to electron microscopy.

This synthesis combines the editorial with selected primary research resources. It is not a systematic review, a complete inventory of all connectomics publications, or an EKTA reproduction.

## 2. Connectomics pipeline

`SPECIMEN → FIXATION/PREPARATION → VOLUME IMAGING → IMAGE ALIGNMENT → SEGMENTATION → PROOFREADING → ANNOTATION → GRAPH CONSTRUCTION → STRUCTURE/FUNCTION ANALYSIS`

Each stage has distinct failure modes and uncertainty. The resulting graph is not a direct, error-free transcription of biological reality.

## 3. Primary resource comparison

| Resource/method | Scale or contribution | Measurement basis | Key limitation |
|---|---|---|---|
| FlyWire adult Drosophila | 139,255 neurons and approximately 54.5 million synapses | Whole-brain serial-section EM, automated reconstruction and community proofreading | One adult female brain; synapse-detection and proofreading completeness vary |
| FlyWire whole-brain annotation | More than 8,400 cell types; graph and annotation hierarchy | Morphology, connectivity, anatomical and cross-connectome cell typing | Annotation hierarchy is curated and versioned, not immutable ground truth |
| MICrONS | Approximately 75,000 functionally imaged neurons; EM reconstruction with >200,000 cells and ~0.5 billion synapses | In vivo calcium imaging registered to postmortem EM | One mouse; proofreading completeness varies across cells and subvolumes |
| SmartEM | Up to ~7-fold acquisition acceleration in reported tests | ML-guided adaptive SEM pixel dwell and selective rescanning | Speed/accuracy depends on initial scan, rescan policy and sample conditions |
| X-ray tomography | Nondestructive 3D ultrastructure; 28 nm isotropic voxel reported for one PXCT dataset | Ptychographic/synchrotron X-ray tomography | Resolution, contrast and penetration differ from EM |
| CABLE | Whole-brain fiber-tract mapping in marmoset/macaque and diseased neonatal human tissue | Cytoarchitecture-based orientation inference validated by viral tracing | Inferred tract direction is not direct tracing of every axon or synapse |
| Light-microscopy connectome | Arbor-net and bouton-net representations of single-neuron connectivity | Probabilistic pairing of registered morphology and predicted boutons | Potential connections are not synapse-level ground truth |

Reported scales are not directly comparable. Some rows describe synapses, some graph edges, some functionally measured neurons and some inferred potential connections.

## 4. Core scientific and engineering findings

### 4.1 Acquisition can become the bottleneck after segmentation improves

SmartEM demonstrates a data-aware acquisition strategy: acquire a fast low-quality overview, infer where higher image quality is needed, then spend longer imaging only selected regions. The transferable engineering pattern is adaptive sensing under a constrained acquisition budget.

This pattern applies conceptually to industrial inspection, remote sensing, microscopy and edge sensing, but its transfer requires domain-specific validation.

### 4.2 Proofreading and annotation are first-class computational stages

FlyWire and MICrONS show that automated segmentation alone does not deliver a reliable connectome. Human proofreading, edit history, annotation provenance and variable completeness must remain visible.

A production knowledge graph should represent at least:
- raw image/volume revision;
- segmentation model and version;
- object identity and merge/split history;
- proofreader or automated correction provenance;
- confidence/uncertainty;
- cell type and annotation version;
- graph projection and edge-generation method.

### 4.3 Structural and functional data must be co-registered, not conflated

MICrONS links functional calcium imaging with EM-derived structure. The modalities answer different questions: calcium imaging measures activity-related signals; EM reveals ultrastructure and synaptic contacts. Registration connects them but does not erase their distinct uncertainty and sampling properties.

### 4.4 Graph completeness and graph confidence are different

A large graph may contain millions of edges but still have incomplete proofread segments, false merges, missed synapses or uncertain annotations. Store edge evidence, confidence, provenance and completeness separately from graph size.

### 4.5 Alternative imaging modalities form a resolution/throughput frontier

X-ray tomography and light microscopy can provide complementary scale, penetration or molecular information. They do not automatically replace EM when synapse-level ultrastructure is required. A modality selection matrix should include spatial resolution, volume, acquisition time, contrast, sample damage, molecular specificity and reconstruction cost.

### 4.6 Comparative connectomics requires population and version awareness

A single connectome is a specimen-level observation. To infer species-level regularities or biological variability, multiple individuals, developmental stages or species are required. Stable cell identity across versions is nontrivial; dataset releases must be pinned and remapping recorded.

## 5. Eight Methods to Watch — discovery queue

The Method of the Year issue identifies eight emerging areas. These are research directions, not one validated technology each:

1. **Virtual cells:** AI-based representations and simulation of cellular state and response.
2. **Intrinsic protein disorder at scale:** methods for studying disordered protein regions across proteomes.
3. **Cancer microbiome:** methods to characterize tumour-associated microbial communities and interactions.
4. **Synthetic enhancer design:** experimental and computational approaches to infer and design enhancer logic.
5. **RNA structure prediction:** methods for predicting folded RNA structures and validating predictions.
6. **Electrophysiology-based cell typing:** linking extracellular recordings to cell identity and function.
7. **Protein editing:** direct molecular modification of proteins as a complement to genome editing.
8. **AI agents for biology:** agentic systems for planning, executing and analysing biological research.

Each direction should enter DISCOVERY first. Do not create canonical claims or implementation recommendations until primary sources, datasets, code, methods and limitations are identified.

## 6. Reusable EKTA engineering patterns

- **Adaptive Acquisition:** allocate measurement time according to uncertainty or predicted information value.
- **Proofreading-Aware Data Lifecycle:** preserve automatic output, human corrections, edit provenance and confidence as separate layers.
- **Multimodal Registration:** connect data in a common coordinate system while preserving modality-specific units and uncertainty.
- **Graph Completeness Accounting:** track observed, inferred, missing, uncertain and validated edges separately.
- **Versioned Biological Identity:** map stable entity identities across dataset releases without assuming raw IDs remain stable.
- **Resolution/Throughput Frontier:** select sensing modalities by task constraints rather than a single headline resolution.
- **Uncertainty Propagation:** propagate image, segmentation, registration and annotation uncertainty into graph analysis.
- **Collaborative Annotation Provenance:** record contributor attribution, review status, conflict resolution and reproducible edits.

## 7. Validation requirements

1. Pin specimen, dataset release and raw-volume revision.
2. Record acquisition parameters, voxel dimensions, section geometry and calibration.
3. Record segmentation model, weights, training domain and inference version.
4. Track proofreading coverage and merge/split edits.
5. Distinguish direct synapses from predicted/probabilistic edges.
6. Preserve coordinate transforms and registration uncertainty.
7. Validate annotations with independent biological evidence.
8. Report graph completeness and confidence, not only node/edge totals.
9. For adaptive imaging, benchmark speed against reconstruction and segmentation accuracy.
10. For cross-specimen claims, use multiple specimens and quantify biological variability.

## 8. Evidence gaps

- EKTA has not independently reproduced FlyWire, MICrONS, SmartEM, CABLE or the light-microscopy connectome.
- The complete data schemas, stable identifiers and update histories have not been normalized.
- Proofreading uncertainty is not yet represented as an EKTA claim/evidence graph.
- Cross-modality coordinate registration has not been independently validated.
- SmartEM and CABLE supplementary parameters have not been extracted fully.
- Data reuse terms differ by dataset, release and asset; license compatibility has not been fully audited.

## 9. Source map

- Method of the Year editorial: https://doi.org/10.1038/s41592-025-02988-6
- FlyWire adult brain: https://doi.org/10.1038/s41586-024-07558-y
- FlyWire whole-brain annotation: https://doi.org/10.1038/s41586-024-07686-5
- MICrONS functional connectomics: https://doi.org/10.1038/s41586-025-08790-w
- SmartEM: https://doi.org/10.1038/s41592-025-02929-3
- CABLE: https://doi.org/10.1038/s41592-025-02865-2
- Light-microscopy connectome reconstruction: https://doi.org/10.1038/s41592-025-02784-2
- X-ray tomography: https://doi.org/10.1038/s41592-025-02891-0
