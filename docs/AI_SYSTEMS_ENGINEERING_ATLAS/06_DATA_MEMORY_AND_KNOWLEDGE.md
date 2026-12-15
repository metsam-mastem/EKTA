# 06 — Data, Memory, Retrieval and Knowledge Systems

## Data classes
| Class | Examples | Authority |
|---|---|---|
| Canonical source | Reviewed Git records and source documents | Governed source of truth |
| Operational state | Session, task, queue, approval | Application database |
| Derived index | FTS, vector, graph projection | Rebuildable |
| Cache | Prompt/response/embedding cache | Disposable and policy-bound |
| Evidence | Source revision, tool output, test report | Traceability record |
| Media object | Image, audio, video, document | Object store plus metadata |

## Memory types
Working context; conversation history; session state; user memory; task checkpoints; organizational knowledge; model knowledge encoded in parameters. They have different scopes and retention semantics. Model context is not durable truth.

## RAG pipeline
Acquire → identity/rights/access check → parse → normalize → deduplicate → segment → enrich metadata → embed/index → retrieve → rerank → assemble evidence → generate → cite → evaluate.

Preserve source ID, revision/hash, chunk ID, page/line/region locator, parser/chunker versions, access policy, license and score semantics.

## Retrieval methods
Lexical/BM25; dense vector; sparse neural; hybrid fusion; cross-encoder reranking; graph traversal; SQL/structured retrieval; multimodal retrieval. A vector database is optional and is not the definition of RAG.

## GraphRAG
GraphRAG connects entities, concepts, events and relations for multi-hop and corpus-level queries. It adds extraction, entity resolution, relation typing and graph query cost. Every extracted claim/edge needs evidence; unknown/conflicting relations remain unresolved.

## Context engineering
Establish task/policy context → include only authorized sources → retrieve → rank/deduplicate → allocate token budget → preserve citations/conflicts → omit irrelevant history → record truncation/compaction. Never blindly append all history or all retrieved documents.

## Evaluation
Measure recall@k, precision@k, MRR/nDCG, citation correctness, groundedness, completeness, abstention quality, freshness, access-control leakage, latency and cost. Persian and RTL require dedicated evaluation sets.

## EKTA reuse
Use `docs/RAG/`, `docs/KNOWLEDGE_INTELLIGENCE/`, `runtime/ekta_runtime/graph.py`, canonical taxonomy and evidence records. Do not create a second canonical graph or source registry.
