# JARYAN OS — Computational Universe
**Project ID:** JOS | **Version:** 0.1.0-foundation | **Status:** PROPOSED
**Host repository:** metsam-mastem/EKTA
**Boundary:** Independent product workspace; EKTA remains the engineering knowledge atlas.

## Product thesis
JARYAN OS is a multi-paradigm computing environment that unifies tools, applications, mathematical objects, spatial workspaces, workflows, runtimes, data and governed AI agents through shared contracts. It is not initially a new kernel and does not claim to replace Linux, Windows, Android or macOS. The first deliverable is a portable user-space environment and orchestration layer running on existing operating systems.

## Product pillars
- **Universal Workspace:** composable 2D, spatial 3D, graph, command and agent views over shared project state.
- **Capability Fabric:** discoverable tools and application capabilities with versioned manifests and explicit permissions.
- **Runtime Fabric:** adapters for native processes, web apps, WASM, containers, language runtimes, simulation and model inference.
- **Workflow Engine:** typed, observable, resumable workflows with validation, approval gates and evidence.
- **Agentic Engine:** identity-bound agents operating only through scoped capabilities and policy checks.
- **Mathematical & Spatial Foundation:** typed quantities, units, coordinate frames, geometry and provenance-aware computation.
- **Knowledge & Data Fabric:** portable project objects, typed relationships, search, versioning and traceable evidence.
- **Governance Plane:** identity, authorization, audit, resource budgets, safety controls and human oversight.

## Non-goals for v0.1
No custom kernel or bootloader; no replacement of every desktop/mobile OS; no mandatory 3D or AI; no treating LLM output as verified computation; no unrestricted agent shell/filesystem/network access; no claims of validated CAD/BIM or safety-critical engineering.

## Engineering documents
- Architecture: docs/ARCHITECTURE.md
- Product specification: docs/PRODUCT_SPEC.md
- Runtime contract: contracts/RUNTIME_CONTRACT.md
- Workflow contract: contracts/WORKFLOW_CONTRACT.md
- Agent governance: contracts/AGENT_GOVERNANCE.md
- Capability manifest schema: contracts/CAPABILITY_MANIFEST.schema.json
- ADR-0001: docs/adr/0001-product-boundary.md
- Roadmap: ROADMAP.md
- Status and evidence: STATUS.md

## Initial implementation strategy
Start as a Linux-first cross-platform user-space shell with a web workspace, local service host, SQLite metadata, filesystem-native project data and adapter-based execution. Keep interfaces transport-neutral. Add Android and desktop packaging after core contracts and security boundaries are tested.

## Rules
Preserve EKTA's canonical taxonomy and governance. Use stable IDs, explicit schema versions and typed relations. Distinguish PROPOSED, IMPLEMENTED, TESTED, VALIDATED and RELEASED. No PASS claim without exact commit and test evidence. External integrations retain their licenses and provenance. Privileged or irreversible actions require policy checks; sensitive operations require human approval.
