# EKTA Claim, Evidence and Traceability Model

**Document ID:** EKTA-DOC-TRACEABILITY-0001  
**Status:** PROPOSED — additive data contract  
**Date:** 2026-12-09

## 1. Purpose

EKTA already has canonical concepts, source metadata, typed concept relations, specialist schemas, and verification-status vocabulary. This model adds a separate cross-cutting contract for connecting assertions to source records, verification events, requirements, decisions, implementations, and tests.

It does not replace the canonical concept schema, source schema, or `taxonomy/relations.yml`. Concept ontology edges and lifecycle traceability links have different semantics and must remain distinct.

## 2. Three record families

| Record | Schema | ID namespace | Responsibility |
|---|---|---|---|
| Claim | `schemas/claim.schema.json` | `EKTA-CLM-NNNNNN` | A bounded assertion with source provenance, status, confidence and limitations |
| Evidence | `schemas/evidence.schema.json` | `EKTA-EVT-NNNNNN` | A source/test/benchmark/review/runtime event with exact revision, method and environment |
| Traceability link | `schemas/traceability-link.schema.json` | `EKTA-TRC-NNNNNN` | A typed edge between stable EKTA artifacts |

These namespaces are proposed and additive. They do not reassign, recycle, or reinterpret any existing ID. Allocation must be collision-checked against the full repository before records are minted. IDs are immutable after assignment.

## 3. Claim semantics

A claim is not a source and is not a test result. It is a statement with explicit scope and uncertainty. A claim must identify at least one source ID. An attached source does not automatically establish correctness or promote the claim to VERIFIED.

Confidence (`low`, `medium`, `high`) is separate from lifecycle status. Limitations and conflicting evidence should be recorded rather than hidden.

## 4. Evidence semantics

Evidence records the actual observation. Every evidence event binds to a 40-character Git revision, environment, method, timestamp, status and summary. PASS is only meaningful for the exact subject, method, environment and revision recorded.

Allowed result vocabulary: `PASS`, `FAIL`, `NOT_RUN`, `BLOCKED`. A planned test is NOT_RUN, not PASS. Source review, static inspection, unit tests, hardware tests and independent review are distinct evidence types.

The schema requires a revision even for NOT_RUN/BLOCKED records so the state being assessed is unambiguous. Where a check could not execute, explain why in the summary/limitations.

## 5. Traceability predicates

- `DECOMPOSES_TO`: a higher-level artifact is broken into a lower-level artifact.
- `SATISFIED_BY`: a requirement is addressed by an implementation or design artifact.
- `IMPLEMENTED_BY`: a specification/decision is realized by an implementation.
- `VERIFIED_BY`: a subject is checked by a test or evidence record.
- `SUPPORTED_BY`: a claim is supported or contextualized by evidence/source.
- `DERIVED_FROM`: an artifact was derived from another artifact.
- `BLOCKED_BY`: progress depends on resolution of another artifact.
- `SUPERSEDES`: a new artifact replaces an older one while preserving history.
- `RELATED_TO`: a non-normative association.

These predicates are a separate registry in the traceability schema. They must not be inserted into the concept ontology relation registry without a reviewed semantic decision.

## 6. End-to-end trace

A target traceability chain is:

`Requirement → Claim / Decision → Implementation → Test → Evidence → Release`

Not every chain has every node. Missing links must remain visible as coverage gaps. A graph edge is not proof that the linked requirement is satisfied; the evidence record and acceptance criteria provide that proof.

## 7. Authority and integrity

- Canonical records live in the Git repository.
- Runtime indexes and graph projections are derived and reproducible.
- Source IDs must resolve to a governed source record before a claim is considered fully traceable.
- Evidence references must resolve to immutable revision/artifact data.
- Link endpoints must resolve to stable IDs before a link is marked VERIFIED.
- Never overwrite historical evidence; append a new event when a rerun produces a new result.
- Do not infer source license or redistribution permission from a URL or public availability.
- No new API write/promotion path is implied by these schemas.

## 8. Validation and rollout

The initial implementation validates the three JSON Schemas and tests representative valid/invalid records. It does not yet scan every existing concept, project, source, decision or test to mint claim/evidence/link records. It does not yet enforce referential integrity across the full repository.

Rollout stages:
1. Schema validation and negative tests.
2. Stable-ID collision scan and source registry mapping.
3. Read-only traceability inventory and coverage report.
4. Controlled authoring templates and validator for record collections.
5. Read-only graph projection and UI navigation.
6. Any canonical write workflow only after immutable revisions, optimistic concurrency, audit events, approval, rollback and threat-model gates.

## 9. Identifier allocation gate

The initial indexed-text observations and the legacy `EKTA-EVD-` collision are recorded in [ID Namespace Audit](ID_NAMESPACE_AUDIT_2026-12-09.md). Proposed `CLM`, `EVT`, and `TRC` namespaces remain unallocated until a deterministic scan over all tracked text blobs and a governed namespace registry are available.

## 10. Acceptance criteria for this phase

- All three schemas pass Draft 2020-12 meta-schema validation.
- Positive and negative unit tests cover required provenance, exact revision, allowed statuses and predicates.
- CI runs the traceability validator and tests.
- Existing concept relation vocabulary, schemas and records remain unchanged.
- No existing ID is reassigned and no historical evidence is rewritten.
