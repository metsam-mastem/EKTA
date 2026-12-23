# ORCHESTRATION-ATLAS
**Atlas of Atlases ID:** `EKTA-ATL-000021`  

**Project ID:** ORCHESTRATION-ATLAS  
**Version:** 0.1.0  
**Status:** RESEARCH_BASELINE / PLAN_ONLY_REFERENCE_STARTED  
**Target:** EKTA  
**Scope:** Universal · Deep · Hybrid  
**Deliverables:** Knowledge Atlas, Reference Architecture, Tool Intelligence, Executable Reference System

## Purpose

ORCHESTRATION-ATLAS is EKTA's cross-domain engineering atlas for the theory, architecture, implementation, operation, verification and governance of orchestration systems spanning software, AI, data, infrastructure, networks, hardware, embedded systems, robotics and industrial automation.

It is an additive knowledge and engineering project. It does not replace EKTA's existing workstream orchestration, Plugin Orchestration control plane, Agent Ecosystem, HES, robotics/manufacturing domains, taxonomy, evidence model or runtime services.

## Repository ownership and reuse

| Existing EKTA capability | Canonical owner | ORCHESTRATION-ATLAS relationship |
|---|---|---|
| Repository workstreams and PR coordination | `orchestration/`, `docs/ORCHESTRATION/` | Reference; do not duplicate |
| Tool/plugin registry, policy and plan-only workflow | `docs/PLUGIN_ORCHESTRATION/`, `orchestration/plugins.yml`, `runtime/ekta_runtime/plugin_orchestrator.py` | Reuse as execution control-plane foundation |
| Agent profiles and plan-only routing | `docs/AGENT_ECOSYSTEM/`, `orchestration/agents.yml` | Reuse; no second agent runtime |
| Hardware/embedded engineering | `docs/HARDWARE_ENGINEERING/` | Cross-link and extend with orchestration interfaces |
| Robotics and manufacturing | `docs/ROBOTICS_MANUFACTURING_FACTORY/` | Cross-link and extend |
| Canonical taxonomy and evidence | EKTA taxonomy, schemas and runtime | Remain authoritative |

## Project documents

- [Architecture](ARCHITECTURE.md)
- [Knowledge Structure](KNOWLEDGE_STRUCTURE.md)
- [Tool and Engine Matrix](TOOL_MATRIX.md)
- [Research and Source Register](RESEARCH_REGISTER.md)
- [Verification and Test Plan](VERIFICATION_PLAN.md)
- [Implementation Roadmap](IMPLEMENTATION_ROADMAP.md)
- [Plan-only workflow example](../../examples/orchestration-atlas/readonly-research-workflow.json)

## Architecture principles

1. Reuse before build: inspect existing EKTA capability before proposing a new service.
2. Capability-based integration: tools declare capabilities; registration does not authorize execution.
3. Deny by default: privileges are external, scoped, expiring and auditable.
4. Plan/execute separation: planning and preview are safe defaults; execution is a separately authorized transition.
5. Adapter isolation: vendor and device engines remain replaceable behind typed contracts.
6. Evidence-backed maturity: proposed, partial, implemented and verified are distinct states.
7. Hybrid deployment: local-first operation with optional workstation, edge and cloud workers.
8. Hardware safety: physical actuation, power, flashing and measurement require dedicated interlocks and approvals.
9. Deterministic core: workflow validation, dependency analysis and state transitions should be deterministic where possible.
10. No duplicate registries: canonical EKTA registries and schemas remain authoritative.

## Initial scope boundaries

**Included:** terminology, theory, taxonomy, patterns, architectures, tool evaluation, standards, integration contracts, workflow planning, resource scheduling, event/state models, security, reliability, testing, reference implementation.

**Excluded from v0.1.0:** autonomous unrestricted execution, arbitrary plugin loading, automatic repository-wide refactors, physical actuation, firmware flashing, privileged shell, secret retrieval, production deployment and claims of exhaustive source coverage.

## Maturity vocabulary

- `PROPOSED`: designed but not implemented.
- `RESEARCH_ONLY`: evidence collection; no runtime guarantee.
- `PARTIAL`: a bounded subset exists.
- `IMPLEMENTED`: code exists in the repository.
- `VERIFIED`: implementation passed named tests with recorded evidence.
- `BLOCKED`: cannot proceed due to a named dependency or constraint.
- `NOT_RUN`: verification has not been executed.

## Current baseline

EKTA already contains a Plugin Orchestration planning foundation, agent profile registry and plan-only routing, hardware engineering architecture, orchestration workstreams and runtime tests. The project reuses these canonical components.

The first plan-only reference fixture and its regression tests have been added. They exercise the existing planner without enabling execution or accepting caller-supplied grants. Automated test execution is pending CI.
