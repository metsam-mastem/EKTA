# RAG Architecture — EKTA

**Document ID:** EKTA-KI-RAG-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Scope

Define a source-grounded retrieval pipeline for EKTA documents, canonical concepts, schemas, code, engineering references and approved connected data. The design supports classic RAG, hybrid retrieval and graph-aware retrieval without making any index canonical.

## 2. Ingestion lifecycle

`DISCOVER → AUTHORIZE → SNAPSHOT → PARSE → NORMALIZE → CLASSIFY → CHUNK → ENRICH → INDEX → EVALUATE → PUBLISH INDEX`

Each ingestion run records:
- run ID, timestamp, actor and policy decision;
- source URI/path, source type, owner, license, access class and acquisition method;
- immutable source revision (Git commit/blob, provider version, or content digest);
- parser/extractor name and version, warnings and extraction completeness;
- canonical entity IDs, aliases, taxonomy references and metadata;
- chunking strategy/version, chunk IDs, parent/source IDs, offsets and content hashes;
- embedding model/provider/version, dimensions, normalization and vector digest;
- index backend, schema/version, build parameters and index generation ID.

A source that cannot be legally or technically ingested is marked BLOCKED; it is not silently copied.

## 3. Chunking and metadata

Use structure-aware segmentation before fixed token windows: headings, sections, code symbols, tables, schema objects, transcript timestamps and page/paragraph locators. Preserve parent-child relationships and source offsets. Overlap is configurable and measured, not assumed beneficial.

Minimum chunk metadata:
`chunk_id`, `source_id`, `source_revision`, `content_hash`, `locator`, `title`, `canonical_ids[]`, `domain_ids[]`, `territory_ids[]`, `layer_ids[]`, `knowledge_type_ids[]`, `language`, `license`, `access_class`, `parser_version`, `chunk_policy_version`.

Never mix access classes in a result set without enforcing the caller's effective permissions before ranking and context assembly.

## 4. Retrieval pipeline

1. Parse the user query and identify language, identifiers, constraints and requested evidence type.
2. Apply tenant/workspace/source access filters before retrieval.
3. Route to exact identifier lookup, lexical retrieval, vector retrieval, graph traversal or structured query as appropriate.
4. Fuse independent result sets using a documented method (e.g. Reciprocal Rank Fusion) with per-channel scores retained.
5. Optionally rerank a bounded candidate set; record model/version and latency.
6. Expand context using parent sections or typed graph neighbors only under explicit depth/token budgets.
7. Deduplicate overlapping chunks while preserving all source locators.
8. Assemble an evidence bundle with source revisions and citation-ready locators.
9. Generate an answer that separates sourced claims, inference, assumptions, conflicts and unknowns.
10. Validate citation coverage and abstain when evidence is insufficient.

## 5. Retrieval modes

| Mode | Best use | Main failure mode |
|---|---|---|
| Exact / identifier | Part numbers, IDs, symbols, versions | Alias gaps |
| Lexical / BM25 | Exact wording and technical terms | Vocabulary mismatch |
| Vector | Semantic similarity and paraphrase | False semantic neighbors |
| Hybrid | Mixed exact and semantic queries | Poor fusion calibration |
| Graph-aware | Dependencies, typed relations, multi-hop questions | Incomplete or stale graph |
| Structured | Metadata, status, version, domain filters | Schema drift |
| Parent/child | Section-level context with precise chunks | Excessive context expansion |

No mode is universally best. Query routing and fusion are benchmark-driven.

## 6. Evidence and answer contract

Every material answer claim should link to one or more retrieved evidence items. Each item must include source identity, revision/digest, locator, extraction state and access/license context. Distinguish:
- direct source quotation or paraphrase;
- graph-derived relationship;
- model-generated inference;
- calculation or external tool result;
- unresolved conflict or missing evidence.

A citation proves where content came from, not that the source is correct. High-impact engineering recommendations require independent verification and domain-specific acceptance criteria.

## 7. Storage and adapter strategy

Start with the least operationally expensive stack that meets measured needs:
- **MVP lexical:** SQLite FTS5, rebuildable local database.
- **MVP metadata/state:** SQLite tables or repository-native manifests.
- **Vector adapter:** evaluate FAISS and LanceDB for embedded/local deployment; Qdrant for a separate local service; pgvector where PostgreSQL is already justified.
- **Graph:** reuse EKTA typed graph and export adapters; do not create a parallel canonical graph.
- **Parsing:** format-specific adapters with bounded resource use and extraction diagnostics.

Selection gates: license, maintenance, platform support (including Android/Termux where relevant), offline behavior, memory/storage cost, backup/rebuild, concurrency, access filtering, and measured retrieval quality. No candidate is approved by being listed here.

## 8. Evaluation

Maintain frozen, versioned query sets with gold source/chunk IDs and expected answer claims. Measure at minimum:
- Recall@k, Precision@k, MRR and nDCG;
- answer faithfulness and citation precision/recall;
- correct abstention and unsupported-claim rate;
- access-control leakage (target zero);
- latency p50/p95, index build time and resource consumption;
- update/delete propagation and stale-index detection;
- multilingual retrieval quality, including Persian/English mixed queries.

Record dataset version, denominator, query distribution, pipeline configuration, embedding version and evaluator. Ragas/BEIR may be evaluated as tooling; their scores do not replace a domain-specific gold set.

## 9. MVP boundary

MVP-0: approved Markdown/PDF/text intake, SHA-256 source manifest, extraction diagnostics, structure-aware chunks, SQLite FTS5, exact-source citations, offline query CLI/API and a small manually reviewed benchmark.

MVP-1: embedding adapter and local vector index; hybrid fusion and reranking only after baseline measurement.

MVP-2: graph-aware retrieval, access filtering, incremental indexing and MCP read-only exposure.

OCR, ASR, broad code indexing, remote ingestion, multi-tenant isolation and autonomous knowledge promotion remain later gated work.
