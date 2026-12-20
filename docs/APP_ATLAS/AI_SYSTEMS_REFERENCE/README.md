# AI Systems Reference — consolidated into EAA

**Canonical parent:** `docs/APP_ATLAS/`  
**Migration:** documentation-only consolidation from `docs/AI_SYSTEMS_ENGINEERING_ATLAS/`  
**Source commit:** `d7394a8c493a647ed1ede913506f1c85557f63a8`  
**Status:** migrated; validation pending.

## Scope

This directory preserves the former atlas's technical documentation as a reference collection within the EKTA Application Atlas. It is not a separate active atlas, registry, runtime, or implementation project.

## Contents

- `01` reference architecture
- `02` component taxonomy
- `03` model and inference systems
- `04` multimodal systems
- `05` agentic systems
- `06` data, memory and knowledge
- `07` infrastructure and deployment
- `08` security, safety and governance
- `09` evaluation and operations
- `10` provider comparison
- `11` implementation guide
- `12` media and visual atlas
- `13` roadmap and acceptance
- `14` mobile AI application ecosystem audit
- `SOURCE_REGISTER.csv` source register
- `system-catalog.json` machine-readable component catalogue

## Deduplication policy

The EAA application identity, observation, evidence and repository-resource ledgers remain canonical for app-level records. The migrated audit is retained as a single source document; no second application registry is created. Source links overlapping with EAA records are cross-references, not duplicate app identities. Shared architecture topics are retained as reference documents rather than copied into EAA schemas or registries.

## Evidence and status constraints

All claims retain their original confidence and status. Research findings are not device verification. Proposed architecture is not implementation. No PASS is inferred from documentation migration.

## Preserved engineering reference model

The former index defined the AI system as a coordinated set of experience, application, orchestration, context, model/tool routing, knowledge, inference and observability components. Its reference topology is retained below:

```mermaid
flowchart TB
 U[Users and clients] --> UX[Experience and sessions]
 UX --> APP[Application and API]
 APP --> ORCH[Orchestration and policy]
 ORCH --> CTX[Context assembly]
 ORCH --> ROUTE[Model and tool routing]
 CTX --> KNOW[Memory / RAG / graph]
 ROUTE --> MODEL[Inference and multimodal engines]
 ROUTE --> TOOLS[Tool broker / MCP / connectors]
 KNOW --> DATA[(Governed sources and derived indexes)]
 MODEL --> OBS[Evaluation / telemetry / audit]
 TOOLS --> OBS
```

### Canonical boundaries retained

- [RAG Engineering Atlas](../../RAG/README.md): ingestion, retrieval, indexes and RAG deployment.
- [Knowledge Intelligence](../../KNOWLEDGE_INTELLIGENCE/README.md): MCP, evidence retrieval and knowledge interfaces.
- [Agent Ecosystem](../../AGENT_ECOSYSTEM/README.md): agent profiles, factory and execution boundaries.
- [Plugin Orchestration](../../PLUGIN_ORCHESTRATION/README.md): tool registry and capability policy.
- [Unified Architecture](../../UNIFIED_ARCHITECTURE.md): repository-wide integration contract.
- [AI Platform Runtime](../../AI_PLATFORM_RUNTIME/README.md): provider-neutral model gateway and worker contract.

No parallel canonical taxonomy, agent registry, RAG store, tool registry or ID namespace is created.

### Learning outcomes

Distinguish model, runtime, agent, workflow, application, platform and service-delivery model; define component contracts; select modular monolith versus distributed services; implement controlled tool use; preserve provenance in retrieval; select deployment profiles; and measure quality, reliability and cost.

### Engineering principle

Start with explicit contracts and a modular deployable unit. Extract a service only when independent scaling, isolation, release cadence, fault containment, ownership or compliance justifies its operational cost. A diagram box is not automatically a microservice.

### Status semantics

RESEARCHED means source discovery completed to the stated scope. PROPOSED means architecture specified but not built. IMPLEMENTED means code/assets exist. VALIDATED means exact checks passed on an identified revision. NOT RUN and BLOCKED remain explicit. Documentation migration does not certify production readiness.
