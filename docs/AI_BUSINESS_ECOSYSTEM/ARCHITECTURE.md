# AI Business Ecosystem — Technical Architecture

**Status:** TARGET ARCHITECTURE / PROPOSED · **Version:** 0.1.0

## 1. Integration topology

```mermaid
flowchart TB
  USER[Business users and admins] --> UI[EKTA Studio / business workspace]
  UI --> API[Existing EKTA API and runtime boundaries]
  API --> IAM[Identity and authorization]
  API --> CORE[Business workspace services]
  CORE --> KNOW[Knowledge Intelligence: retrieval and evidence]
  CORE --> AG[Agent Ecosystem: task profiles]
  AG --> PO[Plugin Orchestration: capability and workflow planning]
  PO --> APPROVAL[Approval and policy gate]
  APPROVAL --> WORK[Approved execution adapters]
  WORK --> CRM[CRM / Helpdesk / Email / ERP connectors]
  WORK --> DATA[Business data services]
  CORE --> METRIC[Usage metering and business metrics]
  AG --> OBS[Tracing, evaluation and audit evidence]
  KNOW --> CANON[EKTA canonical knowledge, sources and evidence]
```

This diagram describes integration intent. It does not assert that the complete execution broker, approval service, tenant SaaS control plane or billing service exists.

## 2. Architectural decisions

- **Reuse-first:** existing EKTA registries, contracts and runtimes remain authoritative.
- **Modular monolith first:** add bounded modules and isolated workers; do not start with a large microservice fleet.
- **Local-first and hybrid:** local models and private deployment are first-class; cloud models/connectors are optional adapters.
- **Canonical vs derived:** reviewed Git-native EKTA records remain canonical. Embeddings, caches, dashboards and tenant-specific indexes are derived projections.
- **Plan before execute:** first deliver read-only discovery and deterministic workflow preview.
- **Deny by default:** the model proposes tool calls; external policy code decides whether they are allowed.
- **Evidence first:** every consequential answer/action links to source revisions, tool inputs/outputs and evaluation records.

## 3. Logical service boundaries

| Boundary | Responsibility | Reuse / implementation note |
|---|---|---|
| Tenant workspace | Organization, users, teams, configuration | New product module; use existing identity patterns where available |
| Business profile | Processes, systems, goals, KPIs | New domain records; reuse canonical IDs/evidence conventions |
| Knowledge adapter | Authorized ingestion and retrieval | Extend Knowledge Intelligence; no second RAG engine authority |
| Agent adapter | Business role/task profiles | Extend Agent Ecosystem schemas and registry |
| Workflow adapter | Business workflow templates and plans | Extend Plugin Orchestration DAG/contracts |
| Connector adapters | CRM, support, mail, ecommerce, ERP | Declarative plugin manifests; one provider at a time |
| Policy/approval | Actor, tenant, resource, action, scope, expiry | Must be outside LLM; existing policy model is the reference |
| Metering | Model/tool usage, budgets, attribution | Add event schema and reconciliation |
| Observability | Traces, failures, evaluations and audit | Extend existing evidence/logging strategy |
| Billing | Subscription and invoices | Provider adapter; not part of core agent runtime |

## 4. Tenant isolation

Initial SaaS candidate: shared PostgreSQL with tenant-scoped rows and enforced database-level policies. This requires:
- tenant ID on every tenant-owned record;
- tenant context derived from authenticated identity, never trusted from an arbitrary request body;
- PostgreSQL Row-Level Security or equivalent enforcement;
- per-tenant object-storage namespace and access checks;
- tenant-aware cache keys, vector filters, queues and logs;
- negative tests proving cross-tenant access is denied;
- backup/restore and export/delete procedures.

Enterprise isolation may later use dedicated database, storage or deployment. Do not promise isolation until tested.

## 5. Request lifecycle

`AUTHENTICATE → AUTHORIZE → RETRIEVE → PLAN → VALIDATE → APPROVE → EXECUTE → VERIFY → AUDIT`

- Authentication identifies a human/service actor.
- Authorization checks tenant, resource, role, agent, connector and requested action.
- Retrieval filters documents by the same access policy.
- Planning produces a typed, deterministic task graph.
- Validation checks schema, target, limits, idempotency and policy.
- Approval records the exact action and expiry.
- Execution uses least-privilege adapters.
- Verification checks actual postconditions, not only model text.
- Audit stores source, actor, model, tool, approval and evidence references.

## 6. Model strategy

Introduce a provider-neutral model gateway only after the model adapter contract is clear. Route by task class:
- low-cost classification/extraction;
- embedding;
- grounded synthesis;
- code or structured reasoning where justified;
- local fallback for privacy/offline profiles.

Model selection must consider license/terms, quality benchmark, latency, context limits, hardware, data handling and total cost. No model is assumed to be best for every task.

## 7. Retrieval strategy

Start with PostgreSQL full-text search plus pgvector where appropriate. Benchmark before adding a separate vector database. Preserve:
- source URI/path and revision;
- document and chunk identity;
- tenant and ACL metadata;
- parser and embedding version;
- citation offsets;
- rights and retention state.

Retrieval relevance is not factual verification. The answer layer must cite evidence and abstain when evidence is insufficient.

## 8. Reliability and operations

- Idempotency keys for external writes.
- Retry with bounded exponential backoff and dead-letter handling.
- Timeouts and cancellation.
- Per-tenant concurrency and token budgets.
- Circuit breakers for provider outages.
- Human escalation for uncertain or high-impact tasks.
- Reconciliation jobs for external systems.
- Restore drills and export/delete tests.

## 9. Deployment profiles

1. **Local single-business:** one organization, local database and local models.
2. **Managed multi-tenant:** shared control plane with verified isolation.
3. **Private tenant deployment:** dedicated environment for enterprise.
4. **Hybrid:** local data/worker with optional hosted model gateway.

Offline means model weights, dependencies, licenses and data are locally available; a Git checkout alone is not an offline AI system.
