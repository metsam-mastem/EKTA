# EKTA RAG Architecture Contract

**Status:** PROPOSED  
**Version:** 0.1.0  
**Architecture style:** modular pipeline + ports/adapters; local-first; rebuildable indexes.

## 1. Logical pipeline

```text
Connectors / Git / Files / API / MCP
              |
              v
Source Registry + ACL + Hash + Revision
              |
              v
Parser Adapters (Docling / MinerU / Unstructured / native)
              |
              v
Normalized Document IR
              |
              v
Structure-aware Chunking + Metadata
              |
      +-------+--------+----------+-------------+
      |                |          |             |
      v                v          v             v
  BM25 index      Dense index  Sparse index  Entity/Graph
      |                |          |             |
      +----------------+----------+-------------+
                       |
                       v
             Query Planning / Routing
                       |
                       v
          Hybrid Retrieval + RRF / Fusion
                       |
                       v
             Reranking + ACL Recheck
                       |
                       v
        Evidence Pack (source IDs + spans)
                       |
                       v
        LLM Answer / Abstain / Conflict
                       |
                       v
            Citations + Audit Trace
                       |
                API / UI / MCP
```

## 2. Bounded component contracts

| Component | Input | Output | Required invariant |
|---|---|---|---|
| Source connector | URI, repository ref, approved scope | Source artifact + identity | Scope and authorization recorded |
| Parser | Artifact + parser profile | Normalized Document IR | Preserve page/section/table/image locators |
| Canonicalizer | IR + source metadata | Document record | Stable ID, hash, revision and provenance |
| Chunker | Canonical document | Chunks + parent links | No orphan chunk; source spans retained |
| Index adapter | Chunks / entities | Derived index entries | Idempotent upsert and deletion by source revision |
| Retriever | Query + scope + ACL | Ranked candidates | Authorization filter applied before disclosure |
| Fusion | Candidate lists | Unified ranking | Explainable rank fusion and source deduplication |
| Reranker | Query + candidate set | Reranked candidates | Bounded candidate count and model/version recorded |
| Evidence packer | Candidates | Cited context | Every claim-supporting item has a resolvable source locator |
| Generator | Query + evidence pack | Answer or abstention | No unsupported source claims; conflicts disclosed |
| MCP adapter | Authenticated tool request | Typed result | Least privilege, schema validation, audit and timeout |

## 3. Data model

Minimum logical entities:

- `Source`: source_id, uri, source_type, owner, license, access_policy, revision, content_hash, fetched_at.
- `Document`: document_id, source_id, title, language, parser_id, parser_version, metadata, status.
- `Chunk`: chunk_id, document_id, parent_chunk_id, ordinal, text, modality, locator, token_count, content_hash.
- `Embedding`: embedding_id, chunk_id, model_id, model_revision, dimensions, vector_ref.
- `Entity`: entity_id, canonical_name, aliases, entity_type, source_refs.
- `Relation`: relation_id, subject_id, predicate, object_id, evidence_refs, confidence.
- `IndexBuild`: build_id, corpus_revision, pipeline_version, backend, started_at, completed_at, status.
- `RetrievalTrace`: trace_id, query_hash, scope, candidate_ids, ranking, latency, model_versions.
- `AnswerEvidence`: answer_id, claim_id, chunk_id, source_locator, support_type.

These are logical contracts; they are not yet database migrations or runtime schemas.

## 4. Retrieval profiles

### Profile A — Lightweight local
- Git-native Markdown/YAML/JSON as canonical store.
- SQLite FTS5 or equivalent lexical index.
- Optional local embedding model and embedded vector store.
- Single-user, offline-capable, low operational overhead.
- Default MVP profile.

### Profile B — Hybrid engineering knowledge
- PostgreSQL + pgvector, lexical search and graph relations.
- RRF fusion, metadata filtering and reranking.
- Local or remote embedding/LLM providers behind adapters.
- API and MCP read tools.

### Profile C — Multimodal corpus
- RAG-Anything or RAGFlow ingestion.
- Docling/MinerU parser adapter selection per file type.
- Text, image, table and equation evidence with page/region locators.
- Separate vision model and extraction provenance.

### Profile D — Graph-enhanced research
- LightRAG or Microsoft GraphRAG as optional graph retrieval engines.
- EKTA typed relations remain canonical; external graph outputs are derived and mapped.
- Explicit corpus-size and indexing-cost controls.

## 5. Retrieval algorithm policy

1. Resolve query language, user scope and authorized corpus.
2. Apply metadata and access filters.
3. Run lexical and dense retrieval in parallel where enabled.
4. Optionally add sparse/late-interaction and graph candidates.
5. Fuse ranks (initial candidate: Reciprocal Rank Fusion).
6. Deduplicate by canonical chunk/source identity.
7. Rerank a bounded top-k candidate set.
8. Build evidence pack with source spans and confidence signals.
9. Generate answer with claim-level citations or abstain.
10. Record latency, token usage, retrieval trace and user feedback.

No fixed top-k, chunk size or model is declared universal; these are benchmark parameters.

## 6. MCP integration boundary

Initial read-only tools:
- `ekta.search_knowledge`
- `ekta.retrieve_evidence`
- `ekta.get_source`
- `ekta.get_concept`
- `ekta.query_knowledge_graph`
- `ekta.get_index_status`

Future write tools (disabled until separately reviewed):
- `ekta.ingest_source`
- `ekta.reindex_source`
- `ekta.propose_knowledge_update`

MCP resources may expose stable knowledge URIs. Prompts may provide reusable research workflows. Tool schemas must be versioned. Authentication, authorization, tenant scope, audit logging, rate limits, timeouts and output-size limits are mandatory before network exposure.

## 7. Security and reliability

- Treat all external documents and retrieved passages as untrusted input.
- Prevent prompt injection from retrieved content from overriding system or tool policies.
- Enforce source ACL at connector, index metadata, retrieval and evidence serialization boundaries.
- Do not send private source content to external models unless provider and data policy explicitly permit it.
- Restrict parser filesystem/network access; validate file type and signatures; impose file-size, page-count, decompression and timeout limits.
- Prevent path traversal, SSRF, unsafe URL fetching and cross-tenant cache/index leakage.
- Use source hash and revision for idempotency; tombstone stale index entries on source deletion.
- Keep index rebuild and backup/restore procedures testable.
- Record model, parser, embedding and index schema versions.

## 8. Evaluation gates

| Dimension | Metrics / tests |
|---|---|
| Retrieval | Recall@k, Precision@k, MRR, nDCG@k, hit rate |
| Answer grounding | Faithfulness, citation precision/recall, claim support rate |
| Completeness | Context recall, answer relevance, abstention correctness |
| Robustness | Paraphrase, multilingual, long-context, adversarial and conflicting-source tests |
| Multimodal | Page/region localization, table cell accuracy, image evidence recall |
| Operations | p50/p95 latency, throughput, index build time, storage and token cost |
| Security | ACL isolation, prompt injection, parser sandbox, SSRF/path traversal |
| Freshness | Source-to-index lag, stale revision rate, deletion propagation |

A benchmark must pin corpus snapshot, questions, relevance judgments, model versions, prompts and configuration. Do not compare scores across unpinned datasets.

## 9. Decision gates

- Do not select one framework as the universal core.
- First build a small adapter spike against EKTA's existing search and canonical concept graph.
- Select a vector backend only after corpus and latency measurements.
- Select a multimodal parser by document-family accuracy and resource cost.
- Select graph RAG only where multi-hop/entity queries justify graph construction cost.
- Keep RAG-Anything as a multimodal candidate adapter, not the canonical EKTA data model.
