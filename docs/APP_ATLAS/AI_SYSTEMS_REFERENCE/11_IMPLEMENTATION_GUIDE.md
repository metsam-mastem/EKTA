# 11 — Implementation Guide and Executable Blueprint

**Goal:** Build a useful, testable, low-cost AI workbench before introducing distributed complexity.

## MVP
Local-first web/PWA UI; one API; provider-neutral model adapter; one local runtime plus optional remote provider; conversation/session persistence; read-only tool registry; lexical search with citations; task/run ledger; structured logs and basic evaluation; explicit policy/approval gates.

Do not start with Kubernetes, a multi-agent swarm, vector cluster or custom model training.

## Logical topology
```mermaid
flowchart TB
 UI[Web / Mobile UI] --> API[Application API]
 API --> POL[Identity and Policy]
 API --> APP[Conversation and Task]
 APP --> CTX[Context Assembler]
 CTX --> FTS[Lexical Retrieval]
 CTX --> GW[Model Gateway]
 GW --> LOCAL[Local Adapter]
 GW --> CLOUD[Optional Remote Adapter]
 APP --> TOOL[Read-only Tool Broker]
 APP --> DB[(SQLite / PostgreSQL)]
 FTS --> DOC[(Canonical documents)]
 TOOL --> AUDIT[(Audit and Run Ledger)]
 GW --> OBS[Logs / Metrics / Evals]
```

## Suggested stack
| Concern | MVP | Upgrade trigger |
|---|---|---|
| API | FastAPI or equivalent | Multi-language needs |
| UI | Static web/PWA | Native capabilities or complex UX |
| State | SQLite | Concurrent writes/tenancy require PostgreSQL |
| Search | SQLite FTS5 | Benchmark and corpus justify dedicated search |
| Model adapter | OpenAI-compatible contract + provider extensions | Capability mismatch |
| Local runtime | llama.cpp or Ollama | GPU throughput requires vLLM/SGLang |
| Jobs | Bounded in-process queue | Durable async jobs needed |
| Media | Filesystem/object store | Scale/retention/replication |
| Telemetry | Structured logs + OpenTelemetry | Fleet-scale metrics/traces |
| Packaging | Python package + static UI | Multi-service deployment |

These are candidate defaults, not adopted EKTA dependencies. Verify hardware, license and platform support.

## Implementation phases
**P0 Contracts:** inspect existing runtime/schema/tests; define request, response, session, model, tool, evidence and run schemas; threat model and data classification.
**P1 Model gateway:** provider-neutral interface; one adapter; timeout/cancel/retry/error handling; capability discovery; conformance tests. Never store API keys in Git.
**P2 Conversation/context:** persist sessions; define retention/deletion; deterministic context selection and token budget; preserve tool-call/result pairing.
**P3 Tool broker:** typed read-only tools; JSON Schema validation; per-tool grants/resource allowlists; audit/deadlines; approval before writes.
**P4 Retrieval:** Git/Markdown ingestion + FTS; source path/commit/hash/line anchors; add embeddings only when benchmark supports.
**P5 Evaluation/ops:** representative test set; quality/latency/cost/failure metrics; regression gates and runbooks.
**P6 Multimodal/distributed:** one modality at a time; async media jobs; split services only when measurable.

## Illustrative request envelope
```json
{
  "request_id": "req_example",
  "tenant_id": "local",
  "session_id": "session_example",
  "task": {"type": "chat", "input": [{"type": "text", "text": "Explain the architecture"}]},
  "model_policy": {"capability": "text_reasoning", "locality": "prefer_local"},
  "tool_policy": {"mode": "read_only", "allowed_tool_ids": []}
}
```
Illustrative only; not an adopted EKTA API. Production schema must define limits and validation.

## Minimum test plan
Adapter contract/mocked provider; timeout/cancel/rate-limit/malformed response; tool schema/authorization denial; prompt injection; session isolation/retention; citation/line anchors; deterministic context budget; cost/concurrency; offline mode; Persian/English and RTL UI.

## Production gate
Security review, performance tests, backup/restore, monitoring, incident response, data deletion, dependency/license review and operational ownership must be evidenced before claiming production readiness.
