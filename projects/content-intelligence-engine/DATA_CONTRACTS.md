# CIE — Data Contracts and Knowledge Package

**Document ID:** EKTA-CIE-DATA-0001  
**Revision:** 0.1.0  
**Status:** PROPOSED

## 1. Contract principles

1. Source identity and revision are immutable inputs to a processing run.
2. Original material is never overwritten by a derived representation.
3. Every extracted section, chunk and claim retains source provenance and a resolvable locator.
4. Model-generated content is marked DERIVED or CANDIDATE until reviewed.
5. Confidence is `null` unless the scoring method is calibrated and versioned.
6. Canonical EKTA IDs are assigned only by the relevant EKTA authority and approval workflow.

## 2. Core records

| Record | Required fields | Purpose |
|---|---|---|
| SourceReference | source_id, upstream_uri, revision_or_digest, media_type, rights_status | Reference to SOURCE/ICI authority |
| Document | document_id, source_id, pipeline_revision, language, extraction_status | One logical extracted document |
| Section | section_id, document_id, heading_path, ordinal, locator | Recovered document structure |
| Chunk | chunk_id, section_id, text_digest, locator_start, locator_end, token_estimate | Stable retrieval unit |
| ClaimCandidate | claim_id, text, source_refs, epistemic_status, validation_status | Atomic claim with evidence links |
| EntityCandidate | entity_id, label, entity_type, source_refs | Candidate named entity/concept |
| RelationCandidate | relation_id, subject_ref, predicate, object_ref, source_refs | Typed directed relation candidate |
| TopicCandidate | topic_id, label, parent_candidate, source_refs | Candidate taxonomy placement |
| ProcessingJob | job_id, state, config_digest, started_at, finished_at, warnings | Durable execution record |
| Artifact | artifact_id, artifact_type, media_type, digest, byte_size, storage_ref | Derived output identity |
| Citation | citation_id, source_id, revision, locator, excerpt_digest | Traceable evidence locator |

## 3. Claim status vocabulary

- Epistemic: `OBSERVED`, `REPORTED`, `INFERRED`, `HYPOTHESIS`, `CONFLICTING`, `UNKNOWN`.
- Validation: `UNREVIEWED`, `SUPPORTED`, `PARTIALLY_SUPPORTED`, `CONTRADICTED`, `UNVERIFIABLE`.
- Promotion: `CANDIDATE`, `APPROVED`, `REJECTED`, `SUPERSEDED`.

These fields are independent. A model's confidence score does not establish epistemic or validation status.

## 4. Knowledge Package layout

```text
knowledge-package/
├── manifest.json
├── source/
│   ├── source-reference.json
│   └── acquisition-evidence.json
├── extracted/
│   ├── document.md
│   ├── document.json
│   └── extraction-diagnostics.json
├── structure/
│   ├── sections.json
│   └── chunks.jsonl
├── summaries/
│   ├── micro.md
│   ├── section-summaries.md
│   └── document-summary.md
├── knowledge/
│   ├── claims.json
│   ├── entities.json
│   ├── relations.json
│   └── topics.json
├── citations/
│   └── citations.json
├── visualizations/
│   ├── topic-tree.mmd
│   └── candidate-graph.mmd
├── reports/
│   └── processing-report.md
└── validation/
    └── quality-report.json
```

## 5. Manifest minimum

`manifest.json` must include package_schema_version, package_id, created_at, source references and digests, pipeline name/version, parser/model versions, configuration digest, artifact inventory (path, media type, byte size, SHA-256), language, warnings and validation summary.

## 6. API surface (proposal)

- `POST /api/v1/projects`
- `GET /api/v1/projects`
- `POST /api/v1/sources/register` — reference existing SOURCE/ICI source; no duplicate acquisition
- `POST /api/v1/jobs`
- `GET /api/v1/jobs/{job_id}`
- `POST /api/v1/jobs/{job_id}/retry`
- `POST /api/v1/jobs/{job_id}/cancel`
- `GET /api/v1/documents/{document_id}`
- `GET /api/v1/documents/{document_id}/summary`
- `GET /api/v1/documents/{document_id}/knowledge-candidates`
- `POST /api/v1/exports`
- `GET /api/v1/exports/{artifact_id}`

All routes are proposals. Existing EKTA APIs and naming conventions must be checked before implementation to avoid collisions.
