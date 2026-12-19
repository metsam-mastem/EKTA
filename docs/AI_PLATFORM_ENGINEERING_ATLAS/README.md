# AI Platform Engineering Atlas (AIPEA)

**Document ID:** EKTA-AIPEA-0001  
**Version:** 0.1.0  
**Status:** RESEARCHED / PROPOSED  
**Domain:** ai-ml-systems

## Purpose
AIPEA describes complete AI platforms as interoperable systems: model access, application and agent runtimes, tools, data and knowledge, user experience, security, operations, governance and commercial delivery. It is an integration and capability-discovery layer, not a replacement for existing EKTA atlases.

## Architecture decision
AIPEA is additive. Existing subsystem authorities remain canonical:

| Concern | Existing EKTA authority | AIPEA responsibility |
|---|---|---|
| System-level AI architecture | AI Systems Engineering Atlas | Platform capability map |
| RAG and retrieval | RAG Engineering Atlas | Retrieval crosswalk |
| MCP and knowledge interfaces | Knowledge Intelligence | Protocol interoperability |
| Memory | Universal Canonical Memory | Memory interface crosswalk |
| Graph/vector systems | Systems Graph/Vector/Signal Atlas | Storage capability map |
| Tool governance | Plugin Orchestration | Capability-policy crosswalk |
| Cross-subsystem contracts | Engineering Fabric | Capability discovery and contracts |
| Product workspaces | EKTA Studio | Experience mapping |
| Execution modes | Runtime Modes | Offline/hybrid/cloud profiles |
| Repository-wide architecture | Unified Architecture | Authority and navigation |

No parallel taxonomy, graph runtime, memory store, RAG index, plugin registry or agent registry is introduced.

## Capability domains
1. Integration and Tooling: MCP, API, SDK, plugins, connectors, browser automation, computer use, CLI, IDE and external services.
2. Data and Knowledge: RAG, vector DB, graph DB, SQL, document stores, context engineering, retrieval, embeddings and knowledge graphs.
3. Security and Governance: guardrails, IAM, sandboxing, audit, policy enforcement, secrets, tenancy and supply-chain controls.
4. Evaluation and Observability: tracing, logs, metrics, evaluation, benchmarks, red teaming, reliability and cost control.
5. Experience Interfaces: chat, voice, vision, files, projects, canvas-like editors, search, workspace, mobile and desktop.
6. Delivery and Operations: CI/CD, packaging, deployment, runtime management, availability, scaling, backup and recovery.
7. Commercial Infrastructure: billing, subscriptions, usage metering, quotas, multi-tenancy, SLA, licensing and marketplace.
8. External Ecosystem: model providers, open-source projects, hosted services, identity providers, payment providers and developer ecosystems.

## Navigation
- [Reference architecture](ARCHITECTURE.md)
- [Capability registry](capability-registry.json)
- [Capability registry schema](../../schemas/ai-platform-capability-registry.schema.json)
- [Interface and integration contracts](INTEGRATION_CONTRACTS.md)
- [Technology and source register](SOURCE_REGISTER.md)
- [Implementation roadmap and acceptance gates](IMPLEMENTATION_ROADMAP.md)

## Reference lifecycle
Discover → Register → Assess → Contract → Integrate → Secure → Evaluate → Operate → Meter → Improve

## Status semantics
EXISTS = inspected repository artifact or capability. RESEARCHED = sources reviewed to stated scope. PROPOSED = documented design, not implemented. IMPLEMENTED = code exists at an identified revision. VALIDATED = named checks passed against an exact revision and environment. NOT RUN and BLOCKED remain explicit.

A technology appearing in a registry is not evidence that it is installed, selected, compatible, secure or production-ready.

## Scope exclusions
AIPEA does not implement a new LLM, duplicate the existing EKTA runtime, deploy cloud infrastructure, create provider accounts, purchase services, store credentials or publish products. Such actions require separately approved execution workstreams.
