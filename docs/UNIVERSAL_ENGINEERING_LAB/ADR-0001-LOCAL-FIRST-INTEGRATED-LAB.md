# ADR-0001: Establish UEIL as an integrated local-first engineering domain

- **Status:** ACCEPTED — owner-approved architecture baseline
- **Date:** 2026-12-11
- **Scope:** EKTA engineering laboratory and execution environment
- **Decision owner:** EKTA project owner
- **Supersedes:** none

## Context

EKTA already contains a Shared Knowledge Control Plane, Engineering Enablement, Computational Engineering Atlas, Hardware Engineering, EID, semiconductor knowledge, Agent Ecosystem, Execution Lab, EKTA Studio, Invention Factory and a proposed Engineering Fabric (PR #93). A coherent architecture is needed to connect these assets to local compute, engineering tools, instruments, devices, fabrication equipment and optional remote/cloud workers.

## Decision proposed

Establish Universal Engineering & Intelligence Laboratory (UEIL) as a specialist domain within EKTA. UEIL coordinates engineering workflows and integrations through existing EKTA architecture and subsystem-owned contracts.

UEIL shall be local-first and offline-capable where dependency closure permits; support single-node, LAN, distributed and cloud-optional profiles; use replaceable toolchain/device adapters; separate capability description, authorization, approval and execution; preserve physical safety controls outside AI/network trust boundaries; and bind designs, simulations, builds, measurements and releases to provenance-bearing evidence.

UEIL shall not create a competing control plane, identity service, graph, knowledge store or global registry; mandate Kubernetes, microservices, NVIDIA hardware or cloud; treat MCP as authorization or safety; allow agents to self-authorize physical operations; or claim calibration, certification, compliance or physical validity without evidence.

## Options considered

1. Independent repository: rejected for this scope because the domain belongs in canonical EKTA and would duplicate coordination.
2. Single monolithic application: rejected because CAD, EDA, simulation, firmware, device and fabrication tools have different lifecycles, platforms and licenses.
3. Integrated EKTA domain with adapters: proposed because it preserves existing knowledge and governance while allowing tool/device substitution.
4. Microservice-first platform: rejected as premature; start within existing modular architecture and isolate workers only where trust/resource boundaries justify it.

## Consequences

Benefits: shared provenance, lower duplication, local operation, replaceable tools, staged hardware investment and commercialization path.

Costs/risks: broad scope, adapter maintenance, heterogeneous hardware, licensing, safety assurance, security, artifact storage and verification complexity.

## Approval record

**Decision:** ACCEPTED  
**Date:** 2026-12-11  
**Authority:** EKTA maintainer instruction to implement the complete UEIL environment inside the canonical EKTA repository.  
**Approved scope:** Local-first integrated engineering domain; modular-core and adapter-based integration; reuse of existing EKTA control-plane and subsystem ownership; offline/LAN/distributed/cloud-optional deployment profiles; explicit authorization and safety boundaries; provenance and evidence requirements.  
**Explicit exclusions:** This approval does not authorize physical device actuation, safety-critical autonomy, cloud billing, external procurement, or production deployment. Each requires separate risk, cost and execution approval.

Acceptance of this architecture baseline does not mean runtime implementation is complete. Each roadmap phase requires its own tests, evidence and release gate.
