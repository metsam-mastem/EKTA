# UCM Architecture

**Document ID:** EKTA-UCM-ARCH-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. System boundary

UCM is the canonical memory envelope, ingestion/transformation pipeline, provenance and validation contract, plus adapters. It is not a second EKTA knowledge platform.

## 2. Logical planes

### Data plane
1. Source acquisition and immutable raw archive.
2. Parsing and modality-specific extraction.
3. Semantic analysis and candidate entity resolution.
4. Structural normalization and canonical record construction.
5. Schema, integrity, provenance and policy validation.
6. Relations and links into existing EKTA graph/registries.
7. Persistence and derived indexes.
8. Retrieval and export.

### Control plane
- Identity and schema registry.
- Policy, permissions and privacy controls.
- Versioning, migrations and audit log.
- Job scheduling, quarantine and review queue.
- Adapter capability registry.

### Interaction plane
- CLI, local API, Web Workbench, mobile capture, AI/Agent adapters and import/export tools.

## 3. Nine logical layers

L1 Source & Acquisition; L2 Parsing & Extraction; L3 Semantic Understanding; L4 Canonical Transformation; L5 Validation & Governance; L6 Knowledge Linking; L7 Persistence & Indexing; plus Control Plane and Interaction Plane.

These are logical responsibilities, not nine mandatory microservices. The first release SHOULD be a modular monolith with clear Python package boundaries.

## 4. Storage topology

Initial implementation:
- SQLite: canonical metadata, claims, relations, provenance and version ledger.
- Filesystem: raw sources, media and export bundles.
- SQLite FTS5: local full-text index.
Later optional adapters:
- EKTA's existing graph service for typed graph integration.
- Qdrant or another vector adapter for semantic retrieval.
- RDF/JSON-LD adapter for semantic interchange.
- DuckDB for analytical workloads.
- OCFL-compatible archive adapter for long-term preservation.

No optional engine is required for the MVP. Indexes and embeddings are derived, rebuildable artifacts.

## 5. Transformation modes

- Structural: deterministic parsing, field mapping, normalization and schema validation; no model required.
- Semantic: entity/claim extraction, alias proposals and relation suggestions; model-assisted but reviewable.
- Cognitive: synthesis of patterns, decisions, experiences and procedural knowledge; high-impact outputs require human review.

## 6. Runtime and deployment

Offline-first local process; optional loopback-only API. Network access is disabled by default. External sync is an explicit adapter with authentication, conflict handling and audit logging. Hardware is currently unknown, so model execution must be pluggable and graceful degradation mandatory.

## 7. Reliability

Use idempotent ingestion keyed by source identity + digest + acquisition context. Use transactional persistence and an outbox/job ledger for derived indexing. Failed extraction goes to quarantine with error details; never discard the source. Rebuild derived indexes from canonical records.

## 8. Integration boundary

Reuse:
- `taxonomy/territories.yml`, `domains.yml`, `layers.yml`, `knowledge-types.yml`, `relations.yml`.
- Existing stable IDs and concept record conventions.
- `runtime/ekta_runtime/graph.py` and `search.py` through adapters.
- Knowledge Intelligence / RAG contracts for evidence-grounded retrieval.
- Repository Integration Map and provenance/evidence governance.

UCM MUST NOT replace these components or define a competing master taxonomy.
