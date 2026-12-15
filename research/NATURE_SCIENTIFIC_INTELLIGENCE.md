# Nature Scientific Intelligence Workflow

**Status:** PROPOSED  
**Scope:** EKTA research intake, evidence extraction, knowledge modeling and engineering translation using Nature Portfolio as one scholarly source family.  
**Initial source records:** EKTA-SRC-000011 and EKTA-SRC-000012.

## 1. Objective

Establish a repeatable, rights-aware pipeline that converts discoverable scholarly research into traceable EKTA knowledge objects without treating publisher reputation, peer review or editorial summaries as automatic verification.

The workflow is additive. It does not replace existing DISCOVERY, ENCYCLOPEDIA, DECISION LAB, EXECUTION LAB, source registry, evidence model or taxonomy.

## 2. Research object classes

Every intake item must be classified before extraction:

| Class | Purpose | Default evidence role |
|---|---|---|
| Original research article | Reports new observations or experiments | Primary research evidence |
| Review / systematic review | Synthesizes prior work | Secondary synthesis |
| Methods / protocol paper | Describes a method or procedure | Method specification; validation depends on evidence |
| Dataset / data descriptor | Describes a dataset | Data provenance and reuse |
| Editorial / perspective / commentary | Expert framing or interpretation | Context and discovery lead |
| News / research highlight | Reports developments | Discovery lead only |
| Correction / retraction / expression of concern | Updates research record | Integrity and lifecycle event |

## 3. Intake pipeline

`DISCOVER → IDENTIFY → CLASSIFY → EXTRACT → NORMALIZE → LINK → APPRAISE → VALIDATE → TRANSLATE → MONITOR`

1. **Discover:** search Nature journals, collections, topic pages and article references; record query and retrieval date.
2. **Identify:** resolve DOI, canonical URL, authors, journal, article type and publication history.
3. **Classify:** assign EKTA domains, territories, layers and knowledge types using existing taxonomy IDs.
4. **Extract:** separate claims, methods, datasets, materials, code, protocols, limitations and conflicts.
5. **Normalize:** create source, claim, method, dataset and concept records with stable identifiers.
6. **Link:** connect claim-to-source, method-to-result, dataset-to-claim and concept-to-concept with typed edges.
7. **Appraise:** evaluate study design, sample, controls, statistics, uncertainty, bias, conflicts and independent evidence.
8. **Validate:** reproduce calculations or protocol steps where feasible; record exact test evidence and status.
9. **Translate:** assess engineering feasibility, resources, safety, maturity, cost and potential application.
10. **Monitor:** watch corrections, retractions, new versions, replications and follow-up studies.

## 4. Claim-level evidence model

Do not attach one confidence label to an entire article. Create atomic claims and link each claim to its supporting location.

Minimum claim fields:
- stable claim ID and concise statement;
- source ID, DOI, canonical URL and exact section/figure/table;
- claim type: observation, association, causal inference, mechanism, prediction, method-performance or interpretation;
- evidence type and study design;
- population/sample/material, conditions and comparator;
- measured outcomes, effect estimate and uncertainty when reported;
- assumptions, limitations, conflicts and alternative explanations;
- replication/independent support and contradictory evidence;
- EKTA review status and reviewer rationale.

Suggested lifecycle statuses: DISCOVERED, EXTRACTED, APPRAISED, CORROBORATED, REPLICATED, CHALLENGED, SUPERSEDED, RETRACTED. These are workflow states, not numerical quality scores.

## 5. Method and protocol extraction

A method record should capture:
- objective and intended use;
- inputs, outputs, equipment, reagents/materials and software;
- step sequence and parameter ranges;
- controls, calibration and quality checks;
- throughput, resolution, sensitivity, specificity and failure modes where reported;
- computational dependencies and versioned code;
- sample preparation and inclusion/exclusion rules;
- safety, ethics, biosafety and regulatory constraints;
- known limitations and replication status.

Never infer an unreported parameter. Mark missing values UNKNOWN and link to the exact source section.

## 6. Reproducibility and data stewardship

Apply the following controls:
- data availability statement and repository/accession identifiers;
- code availability statement, repository and version/commit;
- protocol availability and DOI;
- materials availability and unique resource identifiers where relevant;
- pre-registration and analysis-plan links where applicable;
- environment, dependencies, random seeds and execution instructions for computational work;
- access restrictions and privacy/ethics constraints.

Nature Portfolio policies are a publisher-specific baseline. Domain standards and repository requirements take precedence where more specific.

## 7. Engineering translation gate

A research finding is not automatically an engineering solution. Before creating an implementation recommendation, assess:
- physical or computational mechanism and causal plausibility;
- technical readiness and evidence maturity;
- required equipment, materials, compute, skills and infrastructure;
- cost, energy, throughput, reliability and maintainability;
- safety, ethics, security, environmental impact and regulation;
- scale-up constraints and failure modes;
- IP, licensing and freedom-to-operate questions;
- a minimal experiment or prototype that could falsify the proposed application.

Outputs: opportunity record, feasibility matrix, experiment plan, prototype requirements and explicit go/no-go rationale.

## 8. Knowledge graph relation set

Use existing canonical relation types where available. Proposed semantic relations include:
- CLAIM-SUPPORTED-BY → SOURCE-LOCATION
- METHOD-PRODUCES → RESULT
- DATASET-SUPPORTS → CLAIM
- PROTOCOL-IMPLEMENTS → METHOD
- CONCEPT-EXPLAINS → MECHANISM
- STUDY-REPLICATES → STUDY
- STUDY-CONTRADICTS → CLAIM
- CORRECTION-UPDATES → ARTICLE
- RETRACTION-INVALIDATES → ARTICLE
- FINDING-SUGGESTS → ENGINEERING-OPPORTUNITY

Do not add duplicate relation vocabularies if equivalent canonical types already exist. Map these proposals to existing schemas before implementation.

## 9. Rights and ingestion policy

Default to metadata, DOI/URL, source-location pointers and EKTA-authored synthesis. Do not bulk mirror article text, figures, supplementary files or publisher media. Verify article-specific open-access terms and third-party rights before any reuse. Keep licensed source content separate from original EKTA analysis.

## 10. Automation architecture

Proposed components:
- source discovery adapters (Nature site search and lawful metadata services);
- DOI resolver and metadata normalizer;
- article-type classifier;
- claim/method/dataset extraction with source-location anchors;
- duplicate and version detection;
- evidence appraisal queue;
- taxonomy and graph linker;
- rights and license gate;
- correction/retraction monitor;
- validation and audit report generator.

Human review is mandatory before promoting claims to VERIFIED, CORROBORATED or REPLICATED and before translating findings into safety-critical implementations.

## 11. Acceptance criteria

- Existing EKTA IDs, schemas and taxonomy remain unchanged.
- Every new scientific claim has an exact source locator.
- Article type and evidence role are explicit.
- Source text is not bulk copied.
- Corrections and retractions can supersede prior records without erasing history.
- Every derived engineering recommendation exposes assumptions, limitations and a falsifiable validation plan.
- Automated checks validate front matter, links, identifiers and required metadata.
- Any test not executed is marked NOT RUN.

## 12. Initial discovery tranche

The Nature Methods 2025 retrospective identifies multiplexed sequencing, multi-modal profiling, proteomics, imaging, neuroscience and AI-assisted methods as promising discovery directions. This is a prioritized search queue, not a claim that the underlying methods have been independently validated by EKTA.

The 20 numbered primary references highlighted by the Nature Methods 2025 year-in-review editorial have been individually mapped to EKTA-SRC-000013 through EKTA-SRC-000032. See the [complete reference crosswalk](NATURE_METHODS_2025_REFERENCE_CROSSWALK.md) and the three comparative syntheses: [multimodal single-cell methods](NATURE_MULTIMODAL_SINGLE_CELL_METHODS.md), [spatial omics and model evaluation](NATURE_SPATIAL_OMICS_AND_MODEL_EVALUATION.md), and [proteomics, imaging and connectomics](NATURE_PROTEOMICS_IMAGING_CONNECTOMICS.md).

Priority 1: extract full protocols, supplementary tables, exact performance metrics, data accessions and code versions from the single-cell sequencing papers.  
Priority 2: extract and compare spatial multi-omics, 3D tissue profiling, mechano-transcriptomics and spatial foundation-model papers (EKTA-SRC-000016 through EKTA-SRC-000020). See [Nature Spatial Omics and Model Evaluation](NATURE_SPATIAL_OMICS_AND_MODEL_EVALUATION.md).  
Priority 3: extract and compare single-cell proteomics, protein-interaction modeling, protein-language-model interpretability, fluorescent-probe chemistry, ECM/plant cell-wall imaging, X-ray connectomics and functional-connectivity benchmarks (EKTA-SRC-000022 through EKTA-SRC-000032). See [Nature Proteomics, Imaging and Connectomics](NATURE_PROTEOMICS_IMAGING_CONNECTOMICS.md).  
Priority 4: expand to additional Nature Portfolio journals and research years, including methods, datasets, reviews, corrections and retractions. The 20 numbered primary references in the 2025 Nature Methods year-in-review editorial are now individually mapped to EKTA source records.  
Priority 5: identify cross-domain engineering patterns, with explicit baseline, resource, reproducibility and license controls.

## 13. Evidence state

- Nature Portfolio editorial/reporting policies: RESEARCHED.
- Nature Methods 2025 retrospective: RESEARCHED as editorial discovery source.
- Primary-paper identity and initial method/data/code extraction for DEFND-seq, SUM-seq, UDA-seq, Spatial-Mux-seq, Deep-STARmap/Deep-RIBOmap, spatial mechano-transcriptomics, Nicheformer, Novae, a perturbation-model baseline study, Chip-Tip, Orbitrap Astral single-cell proteomics, SWING, BriDyes, CarboTag, X-ray tomography, functional-connectivity statistics, mScarlet3-H, InterPLM, Rhobo6 and mScarlet3-S2: RESEARCHED.
- Full supplementary extraction and quantitative metric normalization: NOT RUN.
- Schema compatibility validation: NOT RUN.
- Automated Nature feed or API integration: NOT RUN.
- Engineering prototypes: NOT RUN.
