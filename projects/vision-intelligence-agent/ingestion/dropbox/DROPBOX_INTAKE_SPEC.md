# Dropbox Intake and Knowledge Extraction Specification

**Document ID:** VIA-DROPBOX-INTAKE-0001  
**Version:** 0.1.0  
**Status:** PROPOSED  
**Date:** 2026-12-15  
**Owner:** EKTA / VIA

## 1. Purpose

Define a repeatable, auditable workflow that discovers authorized Dropbox objects, captures metadata, extracts modality-specific content, classifies candidate knowledge, builds source-linked knowledge projections and determines whether a source may be retained or moved to Dropbox Deleted files.

The intake pipeline is a source adapter for VIA and EKTA. It must not create a parallel taxonomy, canonical knowledge graph, media archive, agent runtime or identity registry.

## 2. Existing authorities to reuse

- VIA MediaAsset, Observation, EvidenceReference, Annotation, DatasetVersion and AnalysisReport contracts.
- projects/vision-intelligence-agent/schemas/media-asset.schema.json for supported visual/document media after modality mapping.
- EKTA schemas/knowledge-library-asset.schema.json for accepted knowledge assets.
- EKTA source, evidence, provenance, taxonomy, canonical ID and typed-relation registries.
- workflows/knowledge-intake.md for canonical knowledge acceptance.
- VIA security/privacy, rights, model evaluation and human-review boundaries.

The Dropbox source-object manifest is an ingestion record, not a new canonical EKTA knowledge record. Its asset_id is an intake-local identifier. Canonical EKTA IDs are allocated only when a reviewed knowledge item is accepted.

## 3. Scope and non-goals

### In scope

- Recursive and incremental Dropbox inventory with cursor exhaustion.
- File/folder/mount distinction, exact source references and metadata capture.
- Content hashing, duplicate and near-duplicate candidate detection.
- Image, video, audio, document, code, dataset and engineering-file extraction.
- OCR, transcription, frame sampling, visual analysis and structured parsing through replaceable local-first adapters.
- Language detection, topic classification, entity extraction, claim extraction and relationship candidates.
- Evidence-linked summaries, atlases, encyclopedic entries and search projections.
- Retention eligibility assessment and a controlled deletion queue.

### Out of scope

- Silent gallery crawling outside the explicitly authorized Dropbox scope.
- Uploading private media or extracted private content to cloud inference by default.
- Treating filenames, timestamps, model captions or embeddings as verified facts.
- Publishing personal media, private EXIF, private inventory or unreviewed content to public Git.
- Training models on media without a separate training-use authorization.
- Permanent deletion. Dropbox delete moves objects to Deleted files and does not securely erase them.

## 4. Logical architecture

    Dropbox Connector / Local Dropbox API
                 |
                 v
    Inventory Enumerator ---- cursor + snapshot ledger
                 |
                 v
    Metadata Normalizer ---- source-object manifest
                 |
                 v
    Policy Gate -------------- privacy / rights / size / type
                 |
                 v
    Content Acquisition ---- bounded, resumable, read-only
                 |
                 v
    Integrity Layer -------- SHA-256 / MIME sniff / revision
                 |
                 v
    Modality Router
      |       |       |        |        |         |
     image   video   audio   document   code   engineering
      |       |       |        |        |         |
    OCR/VLM frames  ASR    OCR/layout AST/parser boardview/EDA
      \       |       |        |        |         /
                 v
    Observation + Evidence Resolver
                 |
                 v
    Classification / Entity / Claim / Relation Candidates
                 |
                 v
    Human Review + Rights Review
                 |
                 v
    EKTA Knowledge Intake
                 |
                 v
    Search / Forest / Graph / Vector projections
                 |
                 v
    Retention Decision Gate

All stages must be restartable and idempotent. A retry must not create a second logical asset, duplicate accepted knowledge or silently advance a lifecycle state.

## 5. Source identity and manifest

Each Dropbox object receives an intake-local identity derived deterministically from the provider and immutable Dropbox file ID. Filename and path are mutable display/location attributes, not identity.

The manifest records, where available:

- provider and connector version;
- Dropbox file ID, namespace reference, current path and display name;
- object type, extension, MIME type and byte size;
- Dropbox revision, client-modified and server-modified timestamps;
- content SHA-256 after authorized acquisition;
- privacy class, rights state and permitted processing purposes;
- extraction adapters, versions, timestamps and status;
- parent/derivative lineage;
- error, retry and validation state;
- retention decision and deletion eligibility.

A move or rename updates the current path without creating a new source identity. A changed revision or changed content hash creates a new source revision. A matching content hash across different source objects creates a duplicate relationship, not an automatic deletion decision.

## 6. Processing state machine

    DISCOVERED
      -> METADATA_CAPTURED
      -> POLICY_CHECKED
      -> ACQUISITION_QUEUED
      -> ACQUIRED
      -> HASH_VERIFIED
      -> EXTRACTED
      -> ANALYZED
      -> CLASSIFIED
      -> RELATIONS_CANDIDATE
      -> VALIDATION_PENDING
      -> REVIEWED
      -> INDEXED
      -> RETENTION_REVIEW
           |-> RETAIN
           |-> DELETE_ELIGIBLE
           |-> BLOCKED

Terminal/error states include UNSUPPORTED, ACCESS_DENIED, QUOTA_BLOCKED, EXTRACTION_FAILED, INTEGRITY_FAILED, AMBIGUOUS, REVIEW_REJECTED and NOT_RUN.

A stage may be marked complete only when its output and validation evidence are recorded. Missing evidence is not success. Model-generated labels and claims remain candidates until reviewed.

## 7. Modality processing contracts

| Modality | Extraction | Derived outputs | Key validation |
|---|---|---|---|
| Image | Decode, EXIF minimization, OCR, VLM, detector, embedding | Caption, OCR spans, objects, regions, visual clusters | Decode integrity, OCR evidence spans, uncertainty |
| Video | Container metadata, bounded keyframes, audio track, ASR | Scene segments, timestamps, transcript, event candidates | Duration/frame quotas, timestamp alignment |
| Audio | Codec metadata, ASR, optional sound-event analysis | Transcript, language, segments, sound-event candidates | Sample-rate integrity, transcript confidence |
| Document | Text extraction, OCR, layout/table parsing | Sections, tables, claims, references | Page/line anchors, extraction completeness |
| Code/repository | File inventory, parser/AST, dependency and license scan | Modules, symbols, dependencies, security findings | Parser success, path safety, license evidence |
| Engineering/EDA | Format detection, domain parser, net/part/pin extraction | Component/net tables, topology candidates, technical concepts | Parser version, declared counts, referential integrity |
| Dataset/data | Schema and column profiling, missingness, duplicates | Data dictionary, quality report, statistical profile | Grain, freshness, nulls, duplicates, sampling |

No single VLM, OCR, ASR or parser is an oracle. Observations must identify the source hash, extractor/model and version, exact source span/frame/region where applicable, confidence semantics and limitations.

## 8. Knowledge classification

Classification uses existing EKTA taxonomy values. The pipeline may propose territory and operational domain, engineering layer and knowledge type, canonical topic and aliases, named entities, components, materials, tools and methods, source type and evidence class, project relevance and candidate cross-links.

Do not create a new taxonomy value because a file name or model output suggests one. Resolve against existing registries; record UNRESOLVED when no safe mapping exists.

Candidate relations must use registered predicates and known canonical endpoints. Co-occurrence, filename similarity and vector similarity are retrieval signals, not asserted semantic edges.

## 9. Deduplication and data quality

Use two distinct mechanisms:

1. Exact duplicate: same SHA-256 of source bytes.
2. Near duplicate: perceptual image/video hashes or embedding similarity, with threshold, algorithm and version recorded.

Near-duplicate similarity never authorizes deletion. Preserve separate source references, timestamps and provenance even when content is clustered.

Quality checks include metadata completeness, MIME/signature agreement, source revision stability, content hash, extraction coverage, OCR/transcript confidence, unresolved entities, taxonomy validity, evidence anchors, graph endpoint validity and stale-index detection.

## 10. Privacy, rights and execution policy

- Originals and private derivatives remain in user-controlled storage outside public EKTA Git.
- Personal file paths, filenames, EXIF, transcripts, thumbnails and detailed inventory remain private by default.
- Cloud processing is denied unless the exact job, provider, data class, retention terms and budget are explicitly authorized.
- Analysis permission, training permission, redistribution permission and commercial-use permission are separate.
- Public availability or Dropbox possession does not prove copyright ownership or redistribution rights.
- Untrusted parsers run with file-size, duration, memory, CPU and wall-clock limits.
- No credentials, access tokens, session cookies or signed download URLs enter Git or logs.
- The worker must support cancellation and report partial results without fabricating completeness.

## 11. Retention and deletion gate

A file is not deletion-eligible merely because an extractor returned text or a model generated a summary.

Minimum eligibility conditions:

1. Source identity, Dropbox revision and content hash are recorded.
2. Required extraction stages completed, or an explicit policy exception is recorded.
3. Extracted outputs passed format-specific validation.
4. Evidence anchors and source provenance are preserved.
5. Derived records and indexes are committed to the private knowledge store and independently readable.
6. A restore/recovery check is documented for the backup relied upon.
7. No unresolved dependency, unique original, rights hold or review blocker remains.
8. The exact Dropbox paths and expected count are presented in a deletion batch plan.

The delete action is a separate operator-gated operation. It moves items to Dropbox Deleted files. The pipeline must record the returned per-item results and offer the Dropbox restore route. Never permanently erase or empty Deleted files.

Recommended default: RETAIN. Change to DELETE_ELIGIBLE only after all conditions pass. A global authorization to analyze does not waive per-batch deletion evidence.

## 12. Storage and cache policy

- Private manifest and analysis database: user-controlled local storage.
- Temporary acquisition spool: bounded, resumable and purged only after hash-verified persistence.
- Derived thumbnails and normalized media: local cache, content-addressed, rebuildable.
- Search/embedding indexes: rebuildable projections tied to source revision and model/chunker version.
- EKTA Git: schemas, code, generic workflow documentation and rights-cleared knowledge records only.
- Large media, private inventories, model weights and raw datasets: outside ordinary Git history.

The first implementation should use SQLite/FTS for metadata and lexical retrieval, a filesystem content-addressed store for private objects, and optional vector indexing only after measured retrieval needs justify it. Do not introduce a graph database or vector service as a prerequisite.

## 13. Connector capability boundary

The connected Dropbox workflow currently supports recursive listing with cursor pagination, metadata lookup, text extraction for supported files up to 5 MiB, and preview generation. Preview metadata is not equivalent to decoded image pixels for machine analysis; the connector does not provide a general bulk OCR, audio transcription or video-frame extraction interface in this workflow.

Therefore:
- use the connector for authorized discovery and supported text extraction;
- use a separately authenticated local Dropbox API worker for full binary acquisition and multimodal processing;
- do not copy connector credentials or temporary URLs into the local worker;
- require a separate OAuth setup and least-privilege scopes for that worker.

## 14. Implementation phases and acceptance evidence

| Phase | Deliverable | Acceptance evidence | Current status |
|---|---|---|---|
| P0 | Contract, schema and privacy boundary | Schema validation and review | IMPLEMENTED — schema CI PASS; policy review pending |
| P1 | Dropbox inventory adapter and cursor ledger | Fixture tests for pagination/resume; live scan required | IMPLEMENTED — fixture CI PASS; live Dropbox scan NOT RUN |
| P2 | Local acquisition, hash and manifest store | Hash/revision/idempotency tests | NOT IMPLEMENTED — inventory metadata only |
| P3 | Modality extractors | Fixture-based parser/OCR/ASR/video tests | NOT RUN |
| P4 | Classification and knowledge candidates | Taxonomy/evidence/graph validation | NOT RUN |
| P5 | Private search, atlas and encyclopedia projections | Retrieval coverage and provenance tests | NOT RUN |
| P6 | Retention and deletion gate | Restore drill, exact-batch approval and audit log | NOT RUN |

Required engineering sequence: Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate (TEIR). Do not report PASS until evidence exists.

## 15. Initial Dropbox discovery snapshot

The live inventory and per-file names are private user data and must not be copied into this public repository. Store the dated inventory, file paths, hashes, extraction results and personal classifications in the private runtime store. A sanitized aggregate may be published only after an explicit publication review.
