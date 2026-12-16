# EKTA Universal Canonical Memory (UCM)

**Document ID:** EKTA-UCM-README-0001  
**Version:** 0.1.0  
**Status:** SPECIFICATION + FIRST RUNTIME SLICE IN PR; verification pending  
**Date:** 2026-12-16

## Purpose

UCM is EKTA's proposed universal, offline-first memory representation, transformation, provenance, validation and interchange layer. It covers conversational, episodic, semantic, procedural, project, organizational, digital-document, visual, audio, video, spatial, temporal, sensor and agent memory.

UCM is an additive subsystem. It MUST reuse EKTA's existing taxonomy, stable identifiers, typed relations, provenance/evidence conventions, repository governance, graph and search services. It MUST NOT create a competing master taxonomy, parallel concept registry or replacement graph runtime.

## Navigation

- [Runtime v0.1](RUNTIME_V0.1.md)

- [Specification](SPECIFICATION.md)
- [Architecture](ARCHITECTURE.md)
- [Canonical data model](DATA_MODEL.md)
- [Transformation pipeline](PIPELINE.md)
- [Validation and security](VALIDATION_SECURITY.md)
- [Implementation plan](IMPLEMENTATION_PLAN.md)
- [Conversation dossier](CONVERSATION_DOSSIER_2026-12-16.md)
- [Source register](SOURCE_REGISTER.md)
- [Integration contract](INTEGRATION.md)
- [Reference JSON Schema](../../schemas/ucm/memory-record.schema.json)
- [Reference SQLite schema](reference/sqlite-schema.sql)

## Authority and maturity

The Git repository is the durable, reviewable project record. Chat history and model memory are source material, not canonical project authority. This package records decisions and proposals from the 2026-12-16 UCM design conversation; it does not claim that a runtime, database, UI, Agent fleet, migration or test suite has been implemented.

Maturity labels used here:
- **EXISTS:** verified repository artifact or capability.
- **PROPOSED:** designed but not implemented/approved.
- **IMPLEMENTED:** code exists at a stated revision.
- **VERIFIED:** tests or operational evidence exist for an exact revision.
- **NOT RUN / UNKNOWN:** no evidence available.

## Architectural decisions

1. Preserve every source artifact and its provenance; canonicalization never overwrites raw inputs.
2. Canonical records are authoritative structured representations; embeddings, summaries and indexes are derived.
3. The UCM specification is independent of programming language and storage engine.
4. Claims are not automatically facts; epistemic state and evidence are explicit.
5. Contradictions are retained and represented, not silently resolved.
6. All transformations, merges, corrections and derived outputs are traceable and versioned.
7. Deterministic structural processing works without an LLM or network.
8. AI-assisted extraction is advisory and policy-governed.
9. Private user content and sensitive media MUST NOT be committed to a public repository without explicit authorization and rights review.
10. UCM is additive to EKTA's existing architecture and uses stable cross-references.

## First vertical slice

A local CLI ingests Markdown, TXT and JSON, preserves the source, creates source-linked canonical records, validates them against JSON Schema, stores records in SQLite, and exports a portable JSON package. PDF/OCR, multimodal models, vector search and graph reasoning are later adapters.

## Runtime implementation status

A first deterministic runtime slice is proposed in the companion implementation PR: content-addressed raw preservation, source-linked canonical records, SQLite/FTS5, idempotent ingestion, JSONL export and dry-run cleanup planning. It is not yet verified until focused tests and repository CI pass on the exact PR head. See [Runtime v0.1](RUNTIME_V0.1.md).

## Non-goals for v0.1

- Claiming a universal perfect semantic understanding engine.
- Automatically deciding which conflicting statement is true.
- Replacing EKTA's existing taxonomy, graph, search or Knowledge Intelligence.
- Storing private conversation archives in public Git.
- Requiring cloud services or a specific commercial model.
