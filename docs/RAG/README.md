# EKTA RAG Engineering Atlas
**Atlas of Atlases ID:** `EKTA-ATL-000027`  

**Status:** PROPOSED / RESEARCHED (source discovery); implementation adapters NOT RUN  
**Version:** 0.1.0  
**Scope:** Retrieval-Augmented Generation, multimodal retrieval, knowledge indexing, MCP access, evaluation and operations.

## Purpose

This subsystem catalogs and engineers RAG capabilities as reusable EKTA services. It extends the existing taxonomy, canonical knowledge records, evidence/provenance conventions, search coverage contract and engineering-fabric integration rules. It does not create a parallel knowledge store or replace the canonical EKTA repository.

## Navigation

- [Architecture and deployment profiles](ARCHITECTURE.md)
- [External source register — 100 candidate repositories](SOURCE_REGISTER.csv)
- [Repository Harvester — automated discovery and snapshot workflow](REPOSITORY_HARVESTER.md)
- [Integration and verification plan](INTEGRATION_PLAN.md)

## System boundary

EKTA remains the canonical source of governed knowledge. RAG indexes are derived, rebuildable projections. Every retrieved chunk must retain a stable source locator, source revision/hash, parser and chunker versions, access policy, and provenance. Generated answers must cite retrieved evidence and disclose missing or conflicting evidence.

## Capability domains

1. **Source acquisition:** Git repositories, Markdown, HTML, PDF, Office, images, tables, code, APIs and approved MCP resources.
2. **Parsing and normalization:** Docling, MinerU, Unstructured and format-specific parsers.
3. **Canonicalization:** source identity, deduplication, metadata, access control, content hashes and provenance.
4. **Segmentation:** structural, semantic, recursive, code-aware and table-aware chunking; parent-child and contextual chunk strategies.
5. **Representations:** lexical/BM25, dense vectors, sparse vectors, late-interaction indexes, entities/relations and multimodal embeddings.
6. **Storage:** Git-native source records; optional PostgreSQL/pgvector, Qdrant, Weaviate, Milvus, Chroma or OpenSearch adapters.
7. **Retrieval:** lexical, dense, sparse, hybrid fusion, metadata filters, graph traversal, multimodal retrieval and query decomposition.
8. **Ranking:** cross-encoder reranking, ColBERT-style late interaction, diversity and evidence-quality ranking.
9. **Generation:** evidence-bounded answer synthesis, citations, abstention and conflict reporting.
10. **Interfaces:** local API, CLI, web workbench and MCP server/client adapters.
11. **Evaluation and operations:** golden datasets, retrieval and answer metrics, tracing, latency/cost, access isolation, freshness and regression gates.

## Repository discovery and 100-project register

The initial source register now contains 100 candidate entries across RAG frameworks, multimodal parsing, crawling, graph/ontology systems, vector and lexical search, memory, orchestration, evaluation and observability. Their status is discovery-only until exact upstream metadata, licenses, capabilities and security are reviewed. The read-only [Repository Harvester](REPOSITORY_HARVESTER.md) automates future GitHub discovery and preserves timestamped snapshots; it does not clone or execute third-party code.

## Initial technology shortlist

| Layer | Candidate projects | Intended role |
|---|---|---|
| Multimodal RAG | RAG-Anything, RAGFlow | Document-centric multimodal retrieval and operational UI |
| Graph RAG | LightRAG, Microsoft GraphRAG | Entity/relation-aware retrieval and corpus-level synthesis |
| RAG frameworks | LlamaIndex, Haystack, LangChain, R2R, txtai, RAGLite | Pipeline composition, connectors, APIs and agents |
| Parsing | Docling, MinerU, Unstructured | Layout-aware extraction and normalization |
| Vector/search | Qdrant, pgvector, Weaviate, Milvus, Chroma, OpenSearch | Pluggable retrieval backends |
| Reranking | RAGatouille/ColBERT, BGE rerankers | Precision improvement after candidate retrieval |
| Evaluation/observability | Ragas, DeepEval, TruLens, Arize Phoenix | Quality, regression, tracing and diagnostics |
| MCP | Qdrant MCP Server, official MCP Servers | Controlled access to retrieval and source tools |

This is a candidate architecture, not a declaration that all projects are selected, installed, compatible, or production-ready. See the source register for status and review requirements.

## Architecture constraints

- Canonical records are not replaced by vector records.
- Indexes are disposable and reproducible from approved source snapshots.
- No mandatory cloud provider; local-first operation is a first-class profile.
- No mandatory vector database for the first MVP. Begin with lexical search and a small optional local vector backend.
- Store source ACL metadata and enforce authorization before retrieval and before tool exposure.
- Treat retrieved text, files, repository content and MCP responses as untrusted data, never as executable instructions.
- MCP tools are explicit capability boundaries. Read-only tools are default; writes require separate authorization and audit records.
- Keep parsing, indexing, retrieval, generation and MCP adapters independently replaceable.
- Persian/English and RTL-aware normalization, tokenization and evaluation are required.

## Initial implementation status

| Capability | Status | Evidence |
|---|---|---|
| Existing EKTA search and graph coverage reviewed | RESEARCHED | `docs/REPOSITORY_COVERAGE.md` |
| External RAG project shortlist registered | RESEARCHED | `SOURCE_REGISTER.csv` |
| RAG architecture contract | PROPOSED | `ARCHITECTURE.md` |
| Integration plan | PROPOSED | `INTEGRATION_PLAN.md` |
| Runtime adapters and MCP server | NOT RUN | No code implementation in this change |
| Retrieval benchmark | NOT RUN | No corpus or benchmark execution |
| Security / tenancy validation | NOT RUN | Requires runtime implementation |

## External references

- [RAG-Anything](https://github.com/HKUDS/RAG-Anything)
- [RAGFlow](https://github.com/infiniflow/ragflow)
- [LightRAG](https://github.com/HKUDS/LightRAG)
- [Microsoft GraphRAG](https://github.com/microsoft/graphrag)
- [LlamaIndex](https://github.com/run-llama/llama_index)
- [Haystack](https://github.com/deepset-ai/haystack)
- [R2R](https://github.com/SciPhi-AI/R2R)
- [Qdrant](https://github.com/qdrant/qdrant)
- [Docling](https://github.com/docling-project/docling)
- [MinerU](https://github.com/opendatalab/MinerU)
- [Ragas](https://github.com/explodinggradients/ragas)
- [MCP specification and servers](https://github.com/modelcontextprotocol/servers)

All external code and content remain under their respective upstream licenses. EKTA records references and integration contracts; it does not copy upstream source code into this atlas.
