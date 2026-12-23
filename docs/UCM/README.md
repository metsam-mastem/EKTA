# EKTA Universal Canonical Memory (UCM)

**Document ID:** EKTA-UCM-README-0001  
**Version:** 0.2.2  
**Status:** SPECIFICATION + FIRST RUNTIME SLICE; verification pending  
**Date:** 2026-12-20

## Purpose

UCM is EKTA's universal, offline-first memory representation, transformation, provenance, validation and interchange layer. It covers conversational, episodic, semantic, procedural, project, organizational, digital-document, visual, audio, video, spatial, temporal, sensor and agent memory.

UCM is an additive subsystem. It MUST reuse EKTA's existing taxonomy, stable identifiers, typed relations, provenance/evidence conventions, repository governance, graph and search services. It MUST NOT create a competing master taxonomy, parallel concept registry or replacement graph runtime.

## Navigation

- [Integrated memory and context atlas](MEMORY_CONTEXT_ATLAS.md)
- [Runtime v0.1](RUNTIME_V0.1.md)
- [Scoped Context Runtime v0.3](CONTEXT_RUNTIME_V0.3.md)
- [Specification](SPECIFICATION.md)
- [Architecture](ARCHITECTURE.md)
- [Canonical data model](DATA_MODEL.md)
- [Transformation pipeline](PIPELINE.md)
- [Validation and security](VALIDATION_SECURITY.md)
- [Implementation plan](IMPLEMENTATION_PLAN.md)
- [Project execution control and WBS](PROJECT_EXECUTION_CONTROL.md)
- [Applications, operational value and commercialization](APPLICATIONS_AND_VALUE.md)
- [Conversation dossier — 2026-12-16](CONVERSATION_DOSSIER_2026-12-16.md)
- [Conversation archive — 2026-12-20](CONVERSATION_ARCHIVE/2026-12-20-UMCKA-DESIGN.md)
- [Narrative memory](NARRATIVE_MEMORY.md)
- [Temporal memory and heartbeat capture](TEMPORAL_MEMORY.md)
- [Memory classes and domain stacks](MEMORY_STACKS.md)
- [Context Firewall](CONTEXT_FIREWALL.md)
- [Consolidation and Memory Replay](CONSOLIDATION_REPLAY.md)
- [v0.2 roadmap](ROADMAP_V0.2.md)
- [Research and source map](RESEARCH_AND_SOURCE_MAP.md)
- [Source register](SOURCE_REGISTER.md)
- [Integration contract](INTEGRATION.md)
- [Reference memory JSON Schema](../../schemas/ucm/memory-record.schema.json)
- [Narrative record JSON Schema](../../schemas/ucm/narrative-record.schema.json)
- [Temporal event JSON Schema](../../schemas/ucm/event-record.schema.json)
- [Context package JSON Schema](../../schemas/ucm/context-package.schema.json)
- [Reference SQLite schema](reference/sqlite-schema.sql)

## Authority and maturity

The Git repository is the durable, reviewable project record. Chat history and model memory are source material, not canonical project authority. The 2026-12-16 dossier and 2026-12-20 archive are authored syntheses with explicit coverage boundaries; neither is a verbatim export of the user's entire ChatGPT account.

Maturity labels:
- **EXISTS:** repository artifact or capability confirmed by inspection.
- **PROPOSED:** designed but not implemented/approved.
- **IMPLEMENTED:** code exists at a stated revision.
- **VERIFIED:** tests or operational evidence exist for an exact revision.
- **NOT RUN / UNKNOWN:** no evidence available.

## Architectural decisions

1. Preserve source artifacts and provenance; canonicalization never overwrites raw inputs.
2. Canonical records are structured authority; embeddings, summaries and narratives are derived.
3. Claims are not automatically facts; epistemic state and evidence are explicit.
4. Contradictions are retained and represented, not silently resolved.
5. Transformations, merges, corrections and derived outputs are traceable and versioned.
6. Deterministic structural processing works without an LLM or network.
7. AI-assisted extraction is advisory and policy-governed.
8. Private user content and sensitive media MUST NOT be committed to a public repository without explicit authorization and rights review.
9. UCM is additive to EKTA and uses existing stable cross-references.
10. Narrative Memory is a regenerable projection, not the sole truth store.
11. Temporal capture is event-driven plus scheduled/threshold consolidation; heartbeat does not mean indiscriminate repeated writes.
12. Context Firewall enforces relevance, authorization, project isolation and budget before model injection.

## First vertical slice

The existing local runtime slice describes Markdown, TXT and JSON ingestion, raw preservation, source-linked canonical records, SQLite/FTS5, validation, idempotency and JSONL export. Verify the exact implementation branch and tests before claiming operational completion. See [Runtime v0.1](RUNTIME_V0.1.md).

## v0.2 extension

The v0.2 documentation adds narrative projections, temporal dimensions, memory/domain classification, context retrieval governance, consolidation/replay contracts, conversation coverage policy, project execution control and operational/commercial use cases. These are specifications on the feature branch; implementation and test status remain separate.

## Non-goals

- Claiming a universal perfect semantic understanding engine.
- Automatically deciding which conflicting statement is true.
- Replacing EKTA's existing taxonomy, graph, search or Knowledge Intelligence.
- Storing private conversation archives in public Git without explicit authorization and rights review.
- Requiring cloud services or a specific commercial model.
