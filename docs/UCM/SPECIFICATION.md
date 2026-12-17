# UCM Core Specification

**Document ID:** EKTA-UCM-SPEC-0001  
**Version:** 0.1.0-draft  
**Status:** PROPOSED

## 1. Scope

Define a portable envelope for memory records and the minimum requirements for identity, provenance, time, epistemic status, relations, integrity, lifecycle and interchange. Domain-specific payloads are extensible.

## 2. Normative language

The terms MUST, MUST NOT, SHOULD, SHOULD NOT and MAY express requirements within this draft.

## 3. Design principles

Universal, loss-aware, reversible-by-reference, traceable, versioned, interoperable, offline-first, modular, extensible, verifiable, privacy-aware and human-governed.

"Lossless" means the original source bytes or source object remain preserved and addressable; it does not imply that every semantic transformation is mathematically invertible.

## 4. Record envelope

Every canonical record MUST include:
- `ucm_version`: specification version.
- `id`: stable globally unique identifier.
- `record_type`: structural kind (memory, entity, event, document, claim, relation, media_asset, annotation, context, evidence).
- `memory_class`: optional memory nature (episodic, semantic, procedural, working, prospective, organizational, agent, etc.).
- `domain_refs`: references to existing EKTA domain/taxonomy IDs; no duplicate taxonomy.
- `identity`: canonical label and aliases where applicable.
- `content`: typed payload and language metadata.
- `temporal`: event time, recording time and validity interval where known.
- `provenance`: source references and transformation activities.
- `relations`: typed links to other stable IDs.
- `epistemics`: claim status, evidence references and optional confidence dimensions.
- `integrity`: digest algorithm and digest for the preserved source or canonical payload.
- `lifecycle`: status and supersession/deprecation references.
- `extensions`: namespaced extension data.

## 5. Identity

Internal IDs SHOULD use UUIDv7. Portable identifiers SHOULD use a documented namespace form such as `urn:ekta:ucm:{record_type}:{uuid}`. IDs MUST NOT be derived solely from mutable titles, paths or labels. Alias matching MUST NOT silently reassign identity.

## 6. Record type and classification axes

Keep these axes orthogonal:
- `record_type`: what kind of record is this?
- `memory_class`: what memory function does it represent?
- `domain_refs`: which existing EKTA domain(s) does it concern?
- `media_type`: what is the payload representation?
- `epistemic_status`: how is a claim known or asserted?
- `lifecycle_status`: what is the record's operational state?

## 7. Epistemic model

Supported claim statuses: observed, reported, inferred, hypothesized, verified, disputed, refuted, unknown. Status changes MUST be versioned and evidence-linked. A model-generated statement MUST NOT be labeled verified solely because a model emitted it. Confidence is not truth and SHOULD be represented as dimensions (source reliability, extraction quality, identity match, corroboration, temporal validity), not a single unexplained scalar.

## 8. Provenance

Every derived record MUST point to one or more source records or explicitly state that provenance is unavailable. A transformation activity SHOULD record tool/agent identity, version, time, parameters or policy reference, and input/output IDs. Follow W3C PROV concepts where useful.

## 9. Time

Distinguish `occurred_at`, `recorded_at`, `valid_from` and `valid_until`. Unknown time MUST remain null/unknown; do not infer precise dates from vague language. Use ISO 8601 timestamps with timezone where available.

## 10. Relations

Relations MUST be typed and point to stable IDs. Reuse EKTA's existing relation vocabulary and add new predicates only through reviewed taxonomy changes. Useful UCM relation patterns include DERIVED_FROM, ASSERTS, SUPPORTED_BY, CONTRADICTS, SUPERSEDES, SAME_AS_CANDIDATE, PART_OF and REFERS_TO; register additions through EKTA taxonomy governance rather than creating a parallel registry.

## 11. Deduplication and merging

Byte-identical sources may share a content digest while retaining separate acquisition events. Semantic similarity only creates a candidate match. Merge MUST be reviewable, reversible by version/provenance, and MUST preserve all source references and conflicting claims.

## 12. Integrity and storage

Use cryptographic digests for integrity checks, not as proof of truth or authorship. Preserve raw sources separately from canonical records and derived indexes. Storage adapters may include filesystem, SQLite, RDF stores, vector stores and analytical engines.

## 13. Interchange

The normative interchange envelope is JSON. JSON-LD and RDF/Turtle are optional semantic exports. A portable package SHOULD include manifest, schema version, records, source references, digests and license/rights metadata. Markdown, CSV, Parquet and media files are adapters, not replacements for the canonical envelope.

## 14. Compatibility and evolution

Schema changes MUST be versioned. Breaking changes require migration guidance and conformance fixtures. Unknown extension fields SHOULD be preserved. Consumers MUST reject unsupported major versions rather than silently reinterpret them.

## 15. Privacy and rights

Sensitive personal information, credentials, private messages and copyrighted third-party assets MUST NOT be placed in public Git by default. Keep private payloads in local encrypted storage and commit only non-sensitive schemas, code, documentation and authorized metadata.
