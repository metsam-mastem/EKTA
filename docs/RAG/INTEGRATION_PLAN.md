# EKTA RAG Integration Plan

**Status:** PROPOSED  
**Version:** 0.1.0  
**Delivery mode:** controlled, additive, local-first  
**Implementation scope:** documentation and source registry only in this change.

## 1. Existing-state findings

- EKTA already has canonical concept records and a typed concept-graph builder.
- Generic document search is selective; it does not index every project, runtime, integration, tool or test artifact. See `docs/REPOSITORY_COVERAGE.md`.
- Existing repository policy explicitly rejects blind index-root expansion and requires source identity, schema, privacy, size limits and tests before widening coverage.
- Existing runtime adapter execution is bounded; bundled adapters do not enable external network calls, database writes, vector databases, model calls or physical I/O. See `docs/PROCESSING_ADAPTER_RUNTIME.md`.
- RAG and vector search are already recognized in EKTA's knowledge taxonomy and product gap analysis, but that does not establish a working RAG runtime.

## 2. Delivery phases

| Phase | Deliverable | Acceptance criteria | Status |
|---|---|---|---|
| P0 | Source and architecture inventory | Curated repository register, role, disposition and validation status | DOCUMENTED |
| P1 | Baseline benchmark corpus | Versioned public/owned sample corpus, FA/EN questions, relevance judgments, license and privacy review | NOT RUN |
| P2 | Local lexical retrieval | Source registry, parser IR, chunk locators, FTS index, deterministic rebuild | NOT RUN |
| P3 | Dense + hybrid retrieval | Embedding adapter, optional local vector backend, RRF, metadata filters | NOT RUN |
| P4 | Evidence-grounded answer API | Claim-level citations, abstention, conflicting evidence and trace record | NOT RUN |
| P5 | MCP read interface | Search/retrieve/source/concept/graph/status tools; auth, schema, audit, limits | NOT RUN |
| P6 | Multimodal parsing | Docling and RAG-Anything parser spikes; image/table/equation locators | NOT RUN |
| P7 | Graph retrieval | LightRAG/GraphRAG comparison; mapping to EKTA canonical graph | NOT RUN |
| P8 | Evaluation and operations | Retrieval/answer/security regression suite, latency/cost, freshness and recovery | NOT RUN |

## 3. MVP scope

The first runtime increment should be deliberately small:

1. Index only approved Markdown, YAML and JSON knowledge roots already covered by EKTA's search contract.
2. Preserve canonical file path, stable record ID where present, Git revision, content hash and section locator.
3. Add lexical retrieval first; keep current search behavior and graph builder unchanged.
4. Add a retrieval response schema with source citations and explicit NOT_FOUND / CONFLICT states.
5. Add an evaluation fixture with Persian and English queries and manually judged relevant source spans.
6. Add an optional local embedding adapter only after lexical baseline metrics exist.
7. Do not deploy hosted services, add mandatory infrastructure, ingest private user data, or call external model APIs by default.

## 4. Work breakdown structure

- WBS-01 Requirements and source policy
- WBS-02 Canonical document and chunk schemas
- WBS-03 Parser adapter interface and normalization
- WBS-04 Lexical retrieval and source locator
- WBS-05 Embedding and vector-store adapter
- WBS-06 Hybrid fusion and reranking
- WBS-07 Evidence pack and answer contract
- WBS-08 MCP read-only server
- WBS-09 Evaluation corpus and TEIR loop
- WBS-10 Security, performance and recovery validation

Each work item requires owner, dependencies, exact revision, acceptance tests and evidence state.

## 5. Acceptance criteria

- Every retrieved chunk resolves to an immutable source revision and precise locator.
- Index rebuild from the same revision and configuration is deterministic or differences are explicitly explained.
- Re-ingesting an unchanged source is idempotent.
- Deleting or changing a source removes or supersedes stale index entries.
- Access policy is enforced before evidence is returned to UI/API/MCP.
- Answers cite the evidence supporting each material claim or abstain.
- Persian/English queries, Unicode normalization and RTL rendering are tested.
- Retrieval and answer metrics are measured on a pinned corpus and question set.
- Prompt injection, malicious documents, path traversal, SSRF, parser resource exhaustion and cross-scope leakage are tested.
- No production readiness claim is made from documentation-only or unit-test-only evidence.

## 6. Risks and controls

| Risk | Control |
|---|---|
| Duplicate or stale indexes | Content hashes, source revision, idempotent upsert and deletion propagation |
| Hallucinated citations | Claim-to-span mapping and citation validation |
| Prompt injection in documents | Treat retrieved content as data; isolate tool policy and system instructions |
| Private data disclosure | Source ACL at ingestion, retrieval and output; no external provider by default |
| Parser exploits / resource exhaustion | File signature checks, sandboxing, size/page/time limits |
| Excessive infrastructure cost | Lexical-first MVP, local profile, benchmark-gated vector/graph components |
| Framework lock-in | EKTA-owned typed contracts and replaceable adapters |
| Weak evaluation | Pinned dataset, relevance judgments, regression thresholds and human review |

## 7. Decision records required before runtime implementation

- ADR-RAG-001: Canonical source and chunk identity
- ADR-RAG-002: Local lexical index and persistence
- ADR-RAG-003: Embedding model and vector backend
- ADR-RAG-004: Hybrid fusion and reranking strategy
- ADR-RAG-005: MCP transport, authentication and authorization
- ADR-RAG-006: Multimodal parser selection
- ADR-RAG-007: Evaluation dataset, metrics and release thresholds

## 8. Evidence state

This branch adds an architecture specification and a curated upstream source register. It does not install dependencies, copy external source code, modify runtime code, run benchmarks, deploy an MCP server, or validate production security. Those activities remain NOT RUN pending the phased implementation and review.
