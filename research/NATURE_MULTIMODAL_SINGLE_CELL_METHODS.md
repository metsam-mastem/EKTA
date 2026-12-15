# Nature Methods: Multimodal Single-Cell Methods Comparison

**Status:** RESEARCHED — literature-level synthesis  
**Access date:** 2026-12-15  
**Primary records:** EKTA-SRC-000013, EKTA-SRC-000014, EKTA-SRC-000015  
**Discovery record:** EKTA-SRC-000012

## 1. Scope

This comparison extracts three methods highlighted in the Nature Methods 2025 year-in-review editorial and follows the editorial references to the original research articles. It is not a systematic review, meta-analysis or independent laboratory validation.

## 2. Comparative matrix

| Method | Paired modalities / scope | Indexing or assay principle | Demonstrated scale (paper-specific) | Data/code evidence |
|---|---|---|---|---|
| DEFND-seq | Nuclear RNA + genomic DNA | Nucleosome depletion, DNA tagmentation, droplet co-barcoding | Thousands of nuclei in reported demonstrations | GEO GSE224149; Zenodo tumor fragments; Sims Lab code resources |
| SUM-seq | Nuclear RNA + chromatin accessibility (RNA/ATAC) | Sample-specific modality indexing plus second droplet barcode | Up to 1.5 million cells loaded/processed in one channel in described workflow; experimental recoveries vary | GEO GSE253165; EGA EGAD50000001206/01204/01205; EMBL-EBI GitLab analysis |
| UDA-seq | Adaptable multimodal workflow: RNA/VDJ, RNA/chromatin, RNA/CRISPR | Droplet-based first indexing followed by post-droplet second indexing | More than 100,000 high-quality datasets from three dozen frozen clinical biopsy specimens in one reported experiment | GSA PRJCA025219; OMIX007175; GitHub analysis; protocols.io |

Do not compare the scale numbers as if they were measured on the same samples or under identical quality thresholds. They describe different experiments and endpoints.

## 3. Method-specific findings

### 3.1 DEFND-seq

DEFND-seq addresses the linkage of genotype and expression at single-nucleus resolution. The method makes genomic DNA accessible after nucleosome depletion, tagmentates it, and co-encapsulates the nucleus with barcoding and reverse-transcription reagents. The study reports simultaneous nuclear RNA and gDNA libraries, enabling association of expression with copy-number variation and single-nucleotide variants.

Engineering-relevant pattern: preserve identity across two different measurement channels by assigning a shared nucleus-level barcode. This is a general data-association pattern, not a direct substitute for biological validation.

### 3.2 SUM-seq

SUM-seq pairs chromatin accessibility and gene expression. Sample-specific barcodes are introduced for ATAC and RNA before pooled nuclei are processed in droplets, where a second barcode supports nucleus-level demultiplexing even when multiple nuclei share a droplet.

The article reports high throughput and multiplexing across species-mixing, macrophage time-course, T-cell and CRISPR perturbation experiments. Reported constraints include clumping in some cell types and lower RNA complexity than certain lower-throughput multiomic methods.

Engineering-relevant pattern: use hierarchical identifiers (sample index + compartment index) to multiplex multiple entities through shared infrastructure while preserving provenance.

### 3.3 UDA-seq

UDA-seq generalizes a two-round indexing strategy across several multimodal assays. Droplets serve as compartments for the first indexing round; a second indexing step is applied after cells/nuclei are released. The study reports applications to RNA/VDJ, RNA/chromatin and RNA/CRISPR workflows.

The paper reports more than 100,000 high-quality single-cell datasets from three dozen frozen clinical biopsy specimens in a single-channel experiment. Some human-genetics data are controlled access, and the authors disclose a patent application involving some authors.

Engineering-relevant pattern: decouple a first-stage physical partition from a later logical identity-assignment stage, potentially enabling reuse of an existing processing platform across several assay modalities.

## 4. Cross-method synthesis

1. **Identity preservation is the shared architectural primitive.** Each method uses barcodes to maintain association between measurements, samples and source nuclei.
2. **Multiplexing is a resource-efficiency mechanism.** More samples or nuclei share a processing channel, but the gain must be assessed against collision, doublet, ambient-material and quality metrics.
3. **Multimodal data requires explicit alignment.** RNA, DNA, chromatin, VDJ and perturbation outputs cannot be treated as interchangeable; each modality needs its own schema, QC and provenance.
4. **Protocol and software are part of the method.** Reproducibility requires the exact sample handling, reagent/instrument assumptions, code version, reference genome, dependencies and data-access terms.
5. **Scale does not imply universal suitability.** Throughput, sensitivity, resolution, library complexity and sample compatibility are separate dimensions.
6. **Clinical material introduces governance constraints.** Consent, privacy, controlled access, data-use conditions and biosafety must be represented explicitly.

## 5. Proposed EKTA reusable engineering patterns

These are abstract design patterns derived from the methods; they are not claims that the biological protocols can be transplanted directly into other domains.

- **Hierarchical Identity Assignment:** compose stable entity identity from multiple scoped identifiers.
- **Shared-Channel Multiplexing:** increase utilization of a constrained processing resource while tracking collision/error budgets.
- **Late-Binding Indexing:** delay final identity resolution until a later processing stage.
- **Multi-Modal Record Alignment:** connect distinct typed observations to one originating entity without flattening their semantics.
- **Quality-Constrained Scale-Up:** optimize throughput subject to explicit accuracy, recovery, collision and complexity constraints.
- **Protocol-as-Code Traceability:** bind each execution to protocol revision, software environment, input batch and output artifact hashes.

Before canonicalizing these patterns as concepts, map them to existing EKTA concept IDs and relation types to prevent duplication.

## 6. Evidence and validation gaps

- No cross-study quantitative meta-analysis has been performed.
- No matched head-to-head experiment across all three methods has been performed.
- No EKTA laboratory reproduction has been performed.
- Full supplementary protocols and code environments have not been pinned.
- The reported metrics require extraction from figures, tables and supplementary files before quantitative comparison.
- Patent and licensing status requires a separate legal/IP review.
- Controlled-access datasets cannot be treated as public or redistributed.

## 7. Next extraction tasks

1. Extract protocol steps and parameter tables from the three primary papers and supplements.
2. Capture exact code repositories, commit/release versions, dependencies and workflow entry points.
3. Extract data accession metadata, access conditions and checksums where available.
4. Build a metric dictionary for throughput, recovery, doublet/collision rate, RNA complexity, ATAC complexity and sample multiplexing.
5. Compare against ISSAAC-seq, 10x Multiome, sci-RNA/ATAC methods and other relevant baselines using matched metrics.
6. Register only claim-level statements with exact article/figure/table locations and evidence IDs.

## 8. Source map

- DEFND-seq: https://doi.org/10.1038/s41592-024-02579-x
- SUM-seq: https://doi.org/10.1038/s41592-025-02700-8
- UDA-seq: https://doi.org/10.1038/s41592-024-02586-y
- Nature Methods year-in-review: https://doi.org/10.1038/s41592-025-02997-5
- Nature reporting standards: https://www.nature.com/nature-portfolio/editorial-policies/reporting-standards
