# UCM Conversation Dossier — 2026-12-16

**Document ID:** EKTA-UCM-CHAT-0001  
**Status:** authored synthesis of the available conversation context; NOT a verbatim transcript

## Scope and evidence boundary

This dossier consolidates the UCM design discussion available in the current conversation and relevant prior-context summaries. It is not a complete export of the user's entire ChatGPT account, all past chat transcripts, all attachments or every file. Full historical transcripts and private attachments were not available as a single export in this operation. No private conversation archive or personal memory payload is committed here.

## User-approved scope

- Canonical Memory domain: **all**.
- Goal: **both** an independent, portable standard and implementation in EKTA.
- Desired work: comprehensive architecture, standard, runtime engine, databases, transformation, validation and implementation.
- Repository destination: `metsam-mastem/ekta`.
- Request: create documentation from the content and conversations of this chat, connect it to the repository and plan future work.

## Conversation decisions captured

1. Project name: EKTA Universal Canonical Memory (UCM).
2. UCM covers human, AI/agent, knowledge, digital, multimedia, social, spatial, temporal, procedural, organizational, project and sensor memory.
3. Preserve Raw Memory, Canonical Memory and Derived Memory as separate layers.
4. Canonicalization pipeline: ingestion, extraction, atomic decomposition, normalization, entity resolution, canonicalization, provenance, validation, knowledge linking, persistence and indexing.
5. Three transformation levels: structural, semantic and cognitive.
6. Core entities: memory, entity, event, source, claim, evidence, relation, media asset, annotation, context, transformation, version and policy.
7. Epistemic statuses: observed, reported, inferred, hypothesized, verified, disputed, refuted and unknown.
8. Use multi-engine storage pragmatically: SQLite/filesystem first; optional graph, vector, analytical and preservation adapters later.
9. Offline-first; hardware unknown; model adapters must be optional.
10. Contradictions must be retained; semantic merge is a candidate until reviewed.
11. Original source bytes and source anchors must remain available.
12. Workbench target: Memory Explorer, Transformation Studio, Knowledge Graph, Timeline, Validation Center, Merge/Conflict, Archive Manager and Agent Console.
13. Proposed specialist agents: ingestor, semantic analyst, entity resolver, canonicalizer, deduplicator, contradiction auditor, provenance auditor, temporal analyst, curator, validator, security auditor and optimizer.
14. Proposed roadmap: contracts/MVP, transformation, intelligence, knowledge fabric, multimodal and ecosystem publication.
15. Proposed API: ingest, canonicalize, get/update memory, entity/relation access, search, validate, merge proposals, import/export and health.

## Existing EKTA integration findings

The repository's README and integration map identify Git-native approved artifacts as project authority and chat/model memory as non-canonical. Existing foundations include taxonomy registries, stable identifiers, typed relations, a concept graph implementation at `runtime/ekta_runtime/graph.py`, search at `runtime/ekta_runtime/search.py`, Knowledge Intelligence/RAG documentation and a repository integration map.

UCM therefore integrates through adapters and MUST NOT create parallel taxonomy, graph or search authorities.

## Prior EKTA context worth cross-linking

Relevant prior work summarized in available context includes:
- EKTA's second-brain/local-first direction and desire to ingest research, code, documents and media into one navigable knowledge environment.
- Existing Knowledge Intelligence/RAG and systems graph/vector/signal atlas work.
- Repository integration map and repository search/graph coverage limitations.
- Offline/hybrid runtime direction and explicit distinction between documented proposals and verified implementations.

These are contextual pointers, not evidence that UCM code already exists.

## Future work register

- Obtain/export full chat transcripts and attachments through an authorized user-controlled export/import process.
- Build a source manifest with stable IDs, checksums, timestamps, rights and privacy classification.
- Ingest only user-authorized, legally reusable materials.
- Create conversation adapters for ChatGPT JSON/HTML exports and other chat formats.
- Add message-level speaker/time/thread/source anchors.
- Create migration tooling from prior EKTA records without changing existing IDs.
- Build a coverage report that lists imported, skipped, restricted, duplicate and failed sources.

## Explicit non-claims

No UCM runtime, database, schema validator execution, UI, Agent runtime, multimodal extraction or full conversation archive import is claimed as implemented by this dossier.
