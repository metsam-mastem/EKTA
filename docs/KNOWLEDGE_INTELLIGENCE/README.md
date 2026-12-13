# EKTA Knowledge Intelligence — RAG and MCP Integration

**Document ID:** EKTA-KI-ARCH-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — architecture and integration contracts; generalized runtime NOT IMPLEMENTED  
**Scope:** Repository-wide knowledge retrieval and model/tool interoperability

## 1. Purpose

Knowledge Intelligence connects EKTA's canonical engineering knowledge to retrieval, evidence-grounded answers, graph-aware exploration, and external AI applications. It combines two distinct capabilities:

- **RAG:** retrieves relevant, authorized, source-linked evidence and supplies it to a model for synthesis.
- **MCP:** standardizes how AI hosts/clients discover and interact with EKTA or external context and tool services.

RAG is not a protocol and MCP is not a retrieval algorithm. Their integration is an explicit adapter boundary.

## 2. Existing foundations and implementation boundary

Existing EKTA foundations include Git-native canonical records, taxonomy and stable identifiers, source/evidence conventions, a typed concept graph, local-first runtime/search, Plugin Orchestration planning, and a local stdio MCP server in Instagram Content Intelligence (ICI).

The capability catalog already lists SQLite FTS5, OpenSearch, Tantivy, FAISS, Qdrant, pgvector, LanceDB, NetworkX, RDFLib, Ragas, BEIR, LangGraph and LlamaIndex as candidates. Listing is not adoption.

Current limitations include incomplete repository-wide indexing, a graph built from canonical concept records rather than every repository artifact, MCP implementation limited to selected subsystems, and no generalized MCP Client/Server/Gateway or production RAG runtime established by this architecture document.

## 3. Architecture principles

1. Git and reviewed source records remain canonical; indexes, embeddings, caches and graph projections are derived and rebuildable.
2. Preserve source identity, revision, license, access policy and provenance through every transformation.
3. Keep lexical, vector, graph and structured retrieval independently observable and composable.
4. Use hybrid retrieval and reranking only where benchmark evidence demonstrates improvement.
5. Keep MCP protocol transport separate from tool business logic and authorization policy.
6. Treat every external server, tool description, retrieved document and model output as untrusted input.
7. Default to local-first/offline operation; cloud providers are explicit optional adapters.
8. No tool execution, data export, canonical promotion or publication without the relevant capability grant and approval.
9. Never equate retrieval relevance, model confidence or protocol connectivity with factual verification.

## 4. Logical topology

```mermaid
flowchart TB
  HOST[AI Hosts / Agents / Workbenches]
  CLIENT[MCP Client Adapter]
  GATE[MCP Gateway / Policy Enforcement]
  SERVER[EKTA MCP Server]
  TOOLS[Typed Tool Registry]
  RES[Resource and Prompt Registry]
  RAG[Knowledge Retrieval API]
  ING[Ingestion and Index Pipeline]
  LEX[Lexical Index]
  VEC[Vector Index]
  GRAPH[Typed Graph Projection]
  CANON[Git Canonical Records / Sources / Evidence]
  HOST --> CLIENT --> GATE
  GATE --> SERVER
  SERVER --> TOOLS
  SERVER --> RES
  SERVER --> RAG
  RAG --> LEX
  RAG --> VEC
  RAG --> GRAPH
  CANON --> ING
  ING --> LEX
  ING --> VEC
  ING --> GRAPH
```

This is a target topology. It does not assert that all components or edges are implemented.

## 5. Component responsibilities

| Component | Responsibility | Authority |
|---|---|---|
| Source Intake | Discover/import approved files, repositories and connectors | Source manifest and rights policy |
| Normalization | Parse, canonicalize metadata, deduplicate and classify | Schema and canonical IDs |
| Chunk Builder | Create stable, traceable retrieval units | Source revision and chunk policy |
| Embedding Adapter | Generate versioned vector representations | Model/version manifest |
| Lexical Index | Exact terms, identifiers, BM25/FTS | Rebuildable projection |
| Vector Index | Semantic nearest-neighbor retrieval | Rebuildable projection |
| Graph Retriever | Typed traversal and relation-aware expansion | Canonical graph records |
| Retrieval Orchestrator | Query planning, fusion, reranking and context assembly | Retrieval policy |
| RAG Answer Layer | Grounded synthesis, citations and abstention | Evidence bundle |
| MCP Client | Connect to external MCP servers | Per-server trust and grants |
| MCP Server | Expose approved EKTA resources, prompts and tools | Capability policy |
| MCP Gateway | Route, authenticate, authorize, rate-limit and audit | Central policy enforcement |
| Registry | Store server/tool manifests and compatibility metadata | Reviewed registry records |
| Evidence Ledger | Record source revisions, tool calls, outputs and validation | Immutable audit/evidence policy |

## 6. Integration contracts

- RAG services expose typed, versioned internal APIs; MCP tools are thin adapters over those APIs.
- MCP resources expose stable read-oriented context; tools expose bounded operations; prompts provide reusable interaction templates.
- MCP tool calls must use the same policy and audit path as Plugin Orchestration. MCP does not bypass the execution broker.
- Retrieval responses carry source IDs, canonical IDs where available, source revision/digest, chunk ID, offsets/locator, license/access metadata, retrieval method and score semantics.
- Graph traversal returns typed edges with provenance and unresolved-edge status.
- Indexes are disposable projections. Rebuilds must be deterministic for a pinned source snapshot and pipeline manifest, subject to model nondeterminism being recorded.

## 7. Data and trust boundaries

Canonical knowledge → ingestion pipeline → derived indexes → retrieval evidence bundle → model context → answer with citations.

External MCP server → discovery/handshake → compatibility and trust review → per-tool grant → policy gate → isolated execution → validated result → audit/evidence record.

No external content is trusted merely because it arrived through MCP. No private source is transmitted to a remote model or MCP server without explicit policy and user authorization.

## 8. Related EKTA authorities

- `docs/UNIFIED_ARCHITECTURE.md` — repository-wide integration rules.
- `docs/EKTA_INTELLIGENCE/UNDERSTANDING_MODEL.md` — intelligence and evidence contract.
- `docs/PLUGIN_ORCHESTRATION/README.md` — capability policy and workflow planning.
- `docs/COMPUTATIONAL_INTELLIGENCE_ATLAS/CAPABILITY_CATALOG.md` — candidate ecosystem inventory.
- `runtime/ekta_runtime/graph.py` — current canonical concept graph implementation.
- `projects/instagram-content-intelligence/` and `runtime/ekta_runtime/instagram_mcp.py` — bounded local MCP implementation.

## 9. Status semantics

Architecture and integration boundaries: PROPOSED. Existing components retain their own implementation status. General-purpose hybrid RAG service, general MCP client/server/gateway, federated registry, and end-to-end conformance/evaluation are NOT IMPLEMENTED unless separately evidenced in code and tests.
