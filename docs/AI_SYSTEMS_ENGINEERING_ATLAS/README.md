# AI Systems Engineering Atlas
**Atlas of Atlases ID:** `EKTA-ATL-000013`  
**ID:** EKTA-AISEA-0001 · **Version:** 0.1.0 · **Status:** RESEARCHED / PROPOSED · **Domain:** ai-ml-systems

## Purpose
A complete engineering reference for AI products as socio-technical systems—not as a single LLM. Scope includes models, inference, application services, context, orchestration, agents, tools, multimodal processing, data/knowledge, infrastructure, security, evaluation, operations and economics.

## Boundaries and reuse
This atlas is the system-level index. Existing EKTA authorities remain canonical:
- [RAG Engineering Atlas](../RAG/README.md): ingestion, retrieval, indexes and RAG deployment.
- [Knowledge Intelligence](../KNOWLEDGE_INTELLIGENCE/README.md): MCP, evidence retrieval and knowledge interfaces.
- [Agent Ecosystem](../AGENT_ECOSYSTEM/README.md): agent profiles, factory and execution boundaries.
- [Plugin Orchestration](../PLUGIN_ORCHESTRATION/README.md): tool registry and capability policy.
- [Unified Architecture](../UNIFIED_ARCHITECTURE.md): repository-wide integration contract.
- [AI Computational Storage](../HARDWARE_ENGINEERING/AI_COMPUTATIONAL_STORAGE/README.md): hardware and compute.
- [Systems Graph/Vector/Signal Atlas](../SYSTEMS_GRAPH_VECTOR_SIGNAL_ATLAS/README.md): graph and vector systems.
- [AI Platform Runtime](../AI_PLATFORM_RUNTIME/README.md): executable provider-neutral model gateway slice and worker contract.

No parallel canonical taxonomy, agent registry, RAG store, tool registry or ID namespace is created.

## Navigation
1. [System reference architecture](01_SYSTEM_REFERENCE_ARCHITECTURE.md)
2. [Component taxonomy and architecture patterns](02_COMPONENT_TAXONOMY.md)
3. [Model families and inference](03_MODEL_AND_INFERENCE_SYSTEMS.md)
4. [Multimodal systems](04_MULTIMODAL_SYSTEMS.md)
5. [Agentic systems and orchestration](05_AGENTIC_SYSTEMS.md)
6. [Data, memory and knowledge](06_DATA_MEMORY_AND_KNOWLEDGE.md)
7. [Infrastructure and deployment](07_INFRASTRUCTURE_AND_DEPLOYMENT.md)
8. [Security, safety and governance](08_SECURITY_SAFETY_AND_GOVERNANCE.md)
9. [Evaluation and operations](09_EVALUATION_AND_OPERATIONS.md)
10. [Provider comparison](10_PROVIDER_COMPARISON.md)
11. [Implementation guide](11_IMPLEMENTATION_GUIDE.md)
12. [Media and visual atlas](12_MEDIA_AND_VISUAL_ATLAS.md)
13. [Roadmap and acceptance](13_ROADMAP_AND_ACCEPTANCE.md)
14. [Source register](SOURCE_REGISTER.csv)
15. [Machine-readable component catalog](system-catalog.json)
16. [Catalog schema](../../schemas/ai-system-component.schema.json)
17. [Mobile AI application ecosystem audit — Application Atlas](../APP_ATLAS/MOBILE_AI_APP_ECOSYSTEM_AUDIT_2026-12-19.md)

## Reference model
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

## Learning outcomes
Readers should be able to distinguish model, runtime, agent, workflow, application, platform and service-delivery model; design component contracts; select modular monolith vs distributed services; implement safe tool use; build provenance-preserving retrieval; select deployment profiles; and measure quality, reliability and cost.

## Status semantics
RESEARCHED = source discovery completed to stated scope. PROPOSED = architecture specified, not built. IMPLEMENTED = code/assets exist. VALIDATED = exact checks passed on an identified revision. NOT RUN and BLOCKED remain explicit. This atlas does not certify production readiness.

## Engineering principle
Start with explicit contracts and a modular deployable unit. Extract a service only when independent scaling, isolation, release cadence, fault containment, ownership or compliance justifies its operational cost. A diagram box is not automatically a microservice.
