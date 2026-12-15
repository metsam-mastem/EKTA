# EKTA Offline Runtime Specification

## 1. Definition

An operation is offline-capable only if it can complete without DNS, internet access, cloud credentials or remote service calls during that operation. A cached application shell alone does not make the complete application offline-capable.

## 2. Offline capability layers

| Layer | Target implementation | Maturity |
|---|---|---|
| Canonical knowledge | Git checkout and local files | Existing foundation |
| Metadata and operational state | SQLite | Proposed integration |
| Full-text search | SQLite FTS5 | Proposed integration |
| Semantic retrieval | Local embedding model + local vector index | Proposed |
| Knowledge graph | Rebuildable graph projection from typed relations | Proposed |
| Local AI | Ollama or llama.cpp adapter | Candidate; not integrated end-to-end |
| Document processing | Locally installed parsers/OCR | Adapter evaluation required |
| Engineering tools | CLI/editor/CAD/EDA/simulation adapters | Per-tool evaluation |
| Offline PWA | Service Worker shell plus explicit local data strategy | Shell documented in JBR; data layer incomplete |
| Backup | Git bundle/clone plus separate workspace backup | Existing ZIP backup is partial; Git history needs Git-native backup |

## 3. Storage design

Recommended separation:
- `repository/`: canonical Git checkout.
- `.ekta/state/`: SQLite operational state.
- `.ekta/indexes/`: FTS/vector/graph projections.
- `.ekta/cache/`: disposable downloaded or generated cache.
- `.ekta/workspace/`: imports, drafts, backup and restore staging.
- `.ekta/artifacts/`: generated outputs with provenance.
- Credentials: outside the repository in OS credential storage or an approved secret manager.

Do not place a live SQLite database in a folder synchronized concurrently by generic file-sync tools. Each node owns its own database; synchronize logical changesets or explicitly designed records.

## 4. Search and retrieval

Recommended staged implementation:
1. Preserve existing Runtime search behavior.
2. Add SQLite FTS5 as a local, rebuildable index.
3. Add structured filters from canonical taxonomy and metadata.
4. Add optional local embeddings with model name, revision, dimensions and checksum recorded.
5. Combine lexical and semantic retrieval using a documented ranking function.
6. Return source path, record ID, commit/revision and relevant text span for every answer.
7. Keep generated summaries separate from source records.

A vector result without source provenance must not be presented as verified knowledge.

## 5. Local AI

Candidate engines:
- **Ollama:** local model lifecycle and HTTP API; suitable for a straightforward local provider adapter.
- **llama.cpp:** GGUF inference across supported CPU/GPU backends; useful for constrained or custom deployments.

The adapter must expose model inventory, model metadata, health, inference, cancellation/timeout where supported and resource reporting. The API key or endpoint credential must never be persisted in browser local storage or committed to Git.

Model execution is optional. Offline search, browsing and knowledge operations must remain useful without a local LLM.

## 6. PWA constraints

JBR documentation states that its Service Worker caches only same-origin shell assets and does not cache API responses or third-party content. Therefore:
- shell availability is distinct from data availability;
- API offline behavior needs a local persistence and reconciliation design;
- cached content needs revision and freshness metadata;
- sensitive content must not be cached without explicit policy;
- service worker cache invalidation must be versioned;
- tests must include first-load offline, repeat-load offline, stale cache and storage eviction.

## 7. Resource controls

Local providers must declare:
- RAM/VRAM estimate and context-window configuration;
- CPU/GPU backend;
- disk footprint and model checksum;
- concurrency and queue limits;
- thermal/power considerations for mobile;
- cancellation and low-memory failure behavior.

Do not infer model feasibility from parameter count alone. Weights, quantization, context/KV cache, runtime overhead and concurrent tasks all contribute to memory use.

## 8. Offline acceptance

See [Acceptance Test Plan](ACCEPTANCE_TEST_PLAN.md). At minimum, isolate the test host from external network and verify the actual feature path, not just the landing page. Tests are `NOT_RUN` until logs and environment details are recorded.
