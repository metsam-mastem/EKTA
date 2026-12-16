# UCM Implementation Plan and Acceptance Gates

**Document ID:** EKTA-UCM-PLAN-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — no runtime completion claimed

## Phase 0 — Contracts and vertical slice

Deliver: package layout, JSON Schema, SQLite migrations, source archive abstraction, deterministic Markdown/TXT/JSON ingestion, SHA-256, canonical record writer, CLI, export, validation and tests.

Acceptance:
- offline ingest succeeds with network disabled;
- raw input remains unchanged and retrievable;
- every derived record links to source and transformation;
- invalid records are rejected/quarantined with actionable diagnostics;
- repeat ingestion is idempotent;
- export/import round-trip preserves IDs, provenance and payload;
- tests run on a clean checkout.

## Phase 1 — Documents and searchable memory

Add PDF/DOCX parsers, source anchors, SQLite FTS5, metadata extraction, batch jobs and review queue. Parser dependencies are optional and documented.

## Phase 2 — EKTA integration

Adapter to existing taxonomy, concept record model, typed relation registry, graph builder and search service. Add crosswalk validation; do not duplicate registries. Integrate with Knowledge Intelligence/RAG as source-linked retrieval.

## Phase 3 — Semantic assistance

Pluggable local model adapters for claim extraction, entity candidates, aliases and relation suggestions. Require human review for uncertain/high-impact changes. Record model and prompt versions.

## Phase 4 — Multimodal

Image/OCR, audio/ASR, video/frame, spatial/3D and sensor adapters. Keep original media and anchored derivatives.

## Phase 5 — Advanced persistence and Workbench

Optional vector store, RDF/JSON-LD export, DuckDB analytics, archive adapter, Web Workbench, mobile capture and controlled sync.

## Phase 6 — Standard publication

Publish specification, schema, conformance fixtures, compatibility policy, migration guides, examples and extension registry. Establish governance and independent implementation tests before calling it a public standard.

## MVP stack proposal

Python modular monolith; Pydantic for runtime validation; JSON Schema for interchange; SQLite for records and FTS5; filesystem for raw sources; UUIDv7 IDs; SHA-256 integrity; pytest; optional FastAPI later. These are implementation choices, not normative requirements.

## Work breakdown

UCM-001 specification freeze; UCM-002 schema; UCM-003 SQLite migrations; UCM-004 source archive; UCM-005 deterministic ingest; UCM-006 validation; UCM-007 CLI; UCM-008 export/import; UCM-009 EKTA adapters; UCM-010 tests/CI; UCM-011 semantic adapters; UCM-012 multimodal adapters; UCM-013 Workbench.

## Status reporting

Every release report MUST separate design, code present, tests executed, tests passed, known gaps and exact commit SHA. Never report planned work as completed.
