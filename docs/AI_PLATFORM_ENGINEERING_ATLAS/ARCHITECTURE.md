# AIPEA — Reference Architecture

**Document ID:** EKTA-AIPEA-ARCH-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Logical planes

| Plane | Responsibility | Components |
|---|---|---|
| Experience | Human and application interaction | Chat, voice, vision, files, projects, search, workspace, mobile, desktop, IDE |
| Application | Product behavior and session lifecycle | API facade, sessions, projects, workflow state |
| Agent runtime | Multi-step task execution | Agent loop, orchestration, state, checkpoints, tool broker, approvals |
| Model | Model discovery and inference | Model registry, inference adapters, model gateway, routing, fallback, caching |
| Tool integration | External capabilities | MCP, REST/gRPC APIs, SDKs, plugins, connectors, CLI, browser and computer-use adapters |
| Context | Context selection and assembly | Context engineering, memory, retrieval planning, ranking, prompt assembly |
| Knowledge and data | Durable sources and derived projections | Git/source records, SQL, document store, vector index, graph projection, object storage |
| Control and assurance | Cross-cutting policy and verification | IAM, authorization, guardrails, sandboxing, secrets, audit, evaluation, tracing |
| Operations | Build, deploy and operate | CI/CD, packaging, deployment, telemetry, backup and recovery |
| Commercial | Meter and govern use | Tenant, plan, entitlement, quota, usage ledger, billing, subscription, SLA, license, marketplace |

Planes are logical responsibility boundaries. They do not mandate one process, container or microservice per plane.

## 2. Component interaction

```mermaid
flowchart TB
  USER[Human / External Client] --> UX[Experience Interfaces]
  UX --> APP[Application API and Session]
  APP --> RUN[Agent and Workflow Runtime]
  RUN --> CTX[Context Assembly]
  RUN --> MG[Model Gateway]
  RUN --> TB[Tool Broker]
  CTX --> RET[Retrieval Service]
  RET --> LEX[Lexical Search]
  RET --> VEC[Vector Index]
  RET --> GRAPH[Knowledge Graph]
  RET --> DOC[Document / SQL Stores]
  MG --> PROVIDERS[Local and Remote Model Providers]
  TB --> MCP[MCP / API / SDK / Connector Adapters]
  TB --> EXEC[Browser / Computer Use / CLI / IDE]
  RUN --> POLICY[Policy and Approval Engine]
  POLICY --> IAM[IAM / Tenant / Secrets]
  RUN --> OBS[Tracing / Metrics / Audit]
  OBS --> EVAL[Evaluation and Quality Gates]
  APP --> METER[Usage Metering]
  METER --> BILL[Billing / Plans / Entitlements]
  OPS[CI/CD / Deployment] --> APP
  OPS --> RUN
```


## 3. Critical distinctions
- API gateway protects application endpoints; model gateway governs model-provider calls, routing, credentials, quotas and model telemetry.
- MCP is a protocol for exposing/discovering context and tools; REST/gRPC APIs expose service contracts. MCP can wrap APIs but does not replace API management.
- A plugin is a packaged capability/workflow; a connector is an adapter to an external system. A plugin may contain multiple connectors.
- SDK is a programmatic library; CLI is an operator/developer command interface.
- Browser automation targets web workflows; computer use controls a graphical desktop/device surface. Both require scoped sessions and observable actions.
- RAG is a retrieval-and-generation pattern; a knowledge graph is a structured representation of entities and typed relations. Graph retrieval can be one stage in RAG.
- Vector stores index similarity representations; graph stores represent typed nodes and relations. One database may support both, but query semantics remain distinct.
- Context engineering governs selection, ordering, compression, trust, permissions, freshness and budget of context inputs; prompt engineering is one part.
- Evaluation measures a system against criteria; a benchmark is a controlled, repeatable comparison protocol and dataset/task suite.
- Audit records accountable security/business events; tracing records execution causality and latency. Retention and redaction differ.

## 4. Data authority
Canonical sources remain owned by existing EKTA subsystems. Vector indexes, graph exports, caches, search indexes, telemetry, token counters and billing aggregates are derived projections. Every projection identifies source revision, transformation version, timestamp, policy scope and rebuild procedure. Enforce source permissions before returning content to the model.

## 5. Execution profiles

| Profile | Model execution | Data | External tools | Constraints |
|---|---|---|---|---|
| Offline | Local inference | Local stores | Local adapters | Hardware capacity and update process |
| Hybrid | Local and remote selectable | Local-first with controlled sync | Per-connector network policy | Data egress, credentials and cost |
| Cloud | Hosted inference/services | Managed or federated stores | Remote services | Tenant isolation, residency, SLA and vendor risk |

No cloud dependency is mandatory.

## 6. Reliability
Every external call requires timeout, cancellation, bounded retry, idempotency where possible, typed error mapping and correlation identifiers. Retries must not duplicate non-idempotent actions. Long-running tasks require durable checkpoints and explicit cancellation.

## 7. Security invariants
1. Model output, retrieved documents and tool descriptions are untrusted inputs.
2. Tools execute with explicit identity and least privilege.
3. Secrets never enter prompts, source files, telemetry or public manifests.
4. Browser, computer-use and shell execution run in isolated scoped environments.
5. Destructive, financial, publication and permission-changing actions require explicit authorization.
6. Consequential operations emit audit events with actor, target, policy decision, result and correlation ID.
7. Tenant identity and data filters propagate through retrieval, tools, storage, cache and logs.

## 8. Cost controls
Track per request and tenant: provider/model, input/output/cached tokens, embedding and reranking calls, tool calls, browser/compute time, storage, egress, retries, latency, failures and estimated cost. Enforce budgets, quotas, concurrency caps, token limits, caching and alerts.

## 9. Architecture decision rule
Start with the existing EKTA modular runtime and adapter contracts. Add a database, broker, vector service, model gateway or microservice only when a measured requirement, benchmark, isolation need or operational constraint justifies its lifecycle cost.
