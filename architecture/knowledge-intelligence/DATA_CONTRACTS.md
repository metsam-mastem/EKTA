# Knowledge Intelligence — Data and Interface Contracts

**Document ID:** EKTA-KI-CONTRACT-0001  
**Status:** PROPOSED  
**Version:** 0.1.0

This document defines the minimum logical contracts for derived knowledge projections. It does not create new canonical ID namespaces or replace existing EKTA schemas. Concrete field names must be reconciled with current schemas before implementation.

## 1. Canonical reference

A reference must identify the owning record family, existing canonical ID, source revision and repository locator.

Required logical fields:
- `record_type`
- `canonical_id`
- `source_revision`
- `source_path`
- `content_digest`

A path alone is not identity. A reference without a revision is not sufficient for reproducible evidence.

## 2. Forest projection node

Required logical fields:
- `projection_id`
- `canonical_ref` or explicit `grouping_key`
- `view_axis` and `view_value`
- `parent_projection_id` where applicable
- `sort_key`
- `projection_generation`
- `source_revision`

Rules:
- A canonical record may occur in multiple forest projections.
- Projection membership must not create duplicate canonical records.
- Parent-child membership is a navigation relation, not automatically a semantic PART_OF edge.
- Cycles are invalid in a single tree projection; cross-links belong in the graph.
- Each view declares its taxonomy axis and filter.

## 3. Graph edge

Required logical fields:
- `edge_key`
- `subject_ref`
- `predicate_id`
- `object_ref`
- `direction`
- `relation_status`
- `provenance_refs`
- `applicability`
- `recorded_at`

Optional fields:
- `inverse_predicate_id`
- `confidence` with a declared calibration method
- `valid_from`, `valid_until`
- `qualifiers`
- `asserted_by`
- `review_reference`

Rules:
- Subject/object order is semantically significant unless the predicate is registered symmetric.
- Inverse predicates are explicit registry mappings, not guessed string transformations.
- An edge key must be deterministic for the same assertion identity and context.
- Multiple sources may support or dispute the same proposition; do not collapse their provenance.
- Similarity and co-occurrence never create asserted semantic edges by themselves.

## 4. Vector record

Required logical fields:
- `vector_record_id`
- `canonical_ref`
- `chunk_id`
- `chunker_id` and `chunker_version`
- `embedding_model_id` and `embedding_model_version`
- `dimensions`
- `distance_metric`
- `language`
- `content_digest`
- `index_generation`
- `source_revision`
- `access_classification`

Rules:
- Vector values are derived data and may be deleted/rebuilt without changing canonical records.
- A vector is stale if its source revision, chunker, model or access policy no longer matches the active projection contract.
- Query and document embeddings must use compatible model/version and preprocessing contracts.
- Distance values are not probabilities or confidence scores.
- The index must support filtering by access classification before returning content.
- Persist only content permitted by the source's data policy.

## 5. Interpretation package

Required logical fields:
- `interpretation_id`
- `interpretation_type`
- `input_refs`
- `source_spans`
- `method_id` and version
- `model_id` and version where applicable
- `generated_at`
- `status` (CANDIDATE, REVIEW_PENDING, ACCEPTED, REJECTED, SUPERSEDED)
- `limitations`
- `evidence_refs`

Rules:
- A summary must retain source spans or equivalent precise locators.
- Extracted claims are not verified claims.
- Confidence must identify what is being estimated and how it was calibrated.
- Conflicting evidence is represented, not averaged away.
- Accepted canonical facts require the existing review and publication workflow.

## 6. Retrieval response

Each result should include:
- canonical reference and display metadata;
- matched content span;
- match channels (exact, lexical, structured, graph, vector);
- per-channel score and ranking explanation;
- source revision and projection freshness;
- evidence/provenance references;
- access decision;
- uncertainty and coverage warnings.

Do not expose hidden or restricted content in snippets, graph neighbors, vector metadata or explanations.

## 7. Lifecycle event

Each transition should capture:
- existing record reference and source revision;
- prior and next lifecycle state;
- actor or service identity;
- policy and approval reference;
- reason and timestamp;
- evidence and validation references;
- correlation ID.

A lifecycle transition does not authorize code merge, deployment, external publication or destructive source mutation.

## 8. Error and status vocabulary

Use the repository's existing status vocabulary where available. At minimum distinguish:
- `PASS`
- `FAIL`
- `NOT_RUN`
- `BLOCKED`
- `UNKNOWN`
- `STALE`
- `PARTIAL`
- `AMBIGUOUS`

Do not convert missing evidence into a zero score or successful status.
