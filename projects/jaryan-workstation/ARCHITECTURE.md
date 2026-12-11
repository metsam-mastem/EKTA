# System Architecture

**Document ID:** JWSTN-ARCH-0001 · **Version:** 0.2.0 · **Status:** BASELINE

## Architecture decision
Use one contract-driven control plane with independently deployable delivery targets. Keep Workstation distinct from the broader JARYAN OS project. The OS track advances in parallel and consumes stable contracts; it does not block the Linux/Web MVP.

## Logical planes
1. Experience: Web Console and Android Shell.
2. Control: API router, session/profile manager and orchestration.
3. Workspace: project roots, manifests, artifact metadata and snapshots.
4. Capability: tool/model/MCP registry and compatibility resolver.
5. Execution: process, WASM, OCI, model and device adapters.
6. Isolation: filesystem boundaries, namespaces/cgroups where available, sandbox profiles and quotas.
7. Data: filesystem-native artifacts plus rebuildable SQLite operational metadata (future).
8. Governance: identity, policy, approvals, audit and secret handling.
9. Device: Android APIs, USB/Bluetooth/network adapters and optional privileged bridge.
10. OS R&D: boot chain, kernel, DT, firmware, drivers and root filesystem.

## Deployment topology
Web Console and Android Shell call the Local Control API. The API coordinates Workspace Manager, Policy Engine, Capability Registry, Runtime Supervisor and Evidence Store. The supervisor dispatches to separately versioned process, WASM, OCI, model and MCP adapters. The initial process adapter is restricted to a fixed read-only diagnostic registry and is not a general shell. JARYAN OS is a parallel consumer/provider of versioned contracts, not an internal module dependency.

## Core entities
WorkstationProfile; Workspace; CapabilityManifest; Principal; PolicyDecision; Invocation; RuntimeAdapter; Artifact; EvidenceRecord. Each has stable identity, schema version, owner/scope and provenance.

## Execution lifecycle
DISCOVERED → RESOLVED → AUTHORIZED → PREPARED → RUNNING → SUCCEEDED | FAILED | CANCELLED | TIMED_OUT | BLOCKED. Every transition records invocation ID, principal, workspace, adapter version, policy decision and timestamp. A runtime adapter cannot elevate caller authority. A host process is not a sandbox merely because it is a child process.

## Contract rules
HTTP/JSON API with /api/v1 version prefix; JSON Schema for manifests and payloads; adapter ABI independent of app release version; stable event names and correlation IDs; platform clients are adapters over the same contracts.

## Data architecture
Canonical source and user-authored artifacts remain portable files. Runtime indexes may use SQLite but must be rebuildable. Workspace data lives outside the repository. Exports include manifests, hashes and schema versions; secrets and signing keys are excluded.

## Resource and fault management
Adapters declare CPU, RAM, storage, network and battery requirements. Supervisor enforces budgets/timeouts where host primitives allow. Failed plugins must not crash the control plane. Unsupported isolation returns BLOCKED rather than silently degrading.

## JARYAN OS boundary
Consume JARYAN OS contracts only through pinned versions and explicit adapters. No direct import of its internals. The OS track is separate and may later supply a deployment target.
