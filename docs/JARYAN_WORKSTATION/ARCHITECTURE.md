# JARYAN Workstation — System Architecture

**Document ID:** EKTA-ARCH-JW-0001  
**Version:** 0.1.0  
**Status:** APPROVED PRODUCT BASELINE / IMPLEMENTATION STAGED

## 1. Architecture principles

- Local-first: canonical project files and primary execution remain on the owner's device or explicitly selected local worker.
- Shared contracts, independent targets: Android, Web, Linux Runtime and OS Track evolve independently.
- Modular monolith first: keep the control plane cohesive until scaling or isolation requirements justify service extraction.
- Least privilege and deny-by-default: no agent receives authority from prompt text or request payloads.
- Evidence-bound state: a capability is not considered available without a probe or execution result.
- Additive EKTA integration: reuse existing subsystems and preserve their ownership boundaries.
- Destructive operations are out of scope: no wipe, bootloader unlock, partition write, flash, factory reset or recovery operation.

## 2. Logical architecture

```mermaid
flowchart TB
  USER[Human Operator] --> UX[Experience Plane]
  UX --> AND[Android Control App]
  UX --> WEB[Web Workbench]
  AND --> API[Local Control API]
  WEB -->|loopback / paired channel| API
  API --> CORE[Shared Workstation Core]
  CORE --> ID[Identity and Device Registry]
  CORE --> POL[Policy and Approval Engine]
  CORE --> ORCH[Workflow Orchestrator]
  CORE --> EVID[Audit and Evidence Ledger]
  ORCH --> AD[Adapter Registry]
  AD --> LNX[Linux Runtime]
  AD --> MCP[MCP Gateway - future]
  AD --> OCI[OCI / Container Worker - future]
  LNX --> HOST[Local Host Services]
  OS[Parallel OS R&D Track] -. contracts, compatibility .-> CORE
  CORE --> GIT[EKTA Git Source of Truth]
```

The dotted OS relationship denotes a parallel engineering track, not a deployed runtime dependency.

## 3. Planes and components

| Plane | Component | Responsibility | V0.1 |
|---|---|---|---|
| Experience | Android App | Native status, pairing, approvals | Specified |
| Experience | Web Workbench | Browser console and project navigation | Specified |
| Control | Local API | Health, capabilities, plan preview | Implemented |
| Control | Identity/Device Registry | Device IDs, trust state, pairing | Specified |
| Control | Policy Engine | Capability checks and deny decisions | Minimal deny-by-default implementation |
| Control | Orchestrator | DAG, job lifecycle, cancellation | Specified; no execution |
| Execution | Linux Runtime | Process/workspace services | Specified |
| Execution | Sandbox Adapter | OS sandbox / OCI backend | Specified |
| Integration | MCP Gateway | Typed tool exposure | Specified; disabled |
| Evidence | Audit Ledger | Actor, action, revision, outcome | Specified |
| Platform | OS Track | Kernel, boot, DT, firmware and driver feasibility | Parallel research only |

## 4. Target topology

### Local device
- Android remains the host operating system for the first runtime.
- Termux or a future native service hosts user-space runtime components.
- Linux userspace isolation is selected by measured device capabilities; PRoot is not represented as a kernel container.
- API binds to loopback by default.
- Android private storage and privileged APIs are not assumed accessible.

### Optional workers
- A desktop Linux host or remote OCI worker may perform resource-intensive builds.
- Remote execution is opt-in, adapter-based and separately authenticated.
- Remote workers receive scoped job inputs, not unrestricted device access.

### OS Track
The OS track evaluates boot chain, kernel, device tree, firmware, drivers, recovery, verified boot and update strategy. It must not be coupled to the MVP release gate. Device-specific flashing instructions are not an output of this workstream.

## 5. Runtime lifecycle

`DISCOVERED → PROFILED → READY | DEGRADED | BLOCKED`

Job lifecycle target:

`DRAFT → VALIDATED → AUTHORIZATION_PENDING → APPROVED → QUEUED → RUNNING → SUCCEEDED | FAILED | CANCELLED`

V0.1 exposes plan preview only. It cannot transition a request to APPROVED, QUEUED or RUNNING.

## 6. Shared contract boundaries

- Product manifest: target IDs, runtime profile, compatible contract versions and feature flags.
- Device profile: hardware/OS observations with source and timestamp.
- Capability declaration: adapter-provided capability plus probe evidence and maturity.
- Action request: typed intent; caller-supplied grants are forbidden.
- Approval grant: signed, short-lived, target-bound authorization issued by a trusted broker (future).
- Job record: immutable input digest, policy decision, actor, adapter version, outcome and evidence.
- Artifact record: content digest, provenance, media type and retention policy.

## 7. Runtime placement and resource tiers

| Tier | Execution placement | Intended workload |
|---|---|---|
| T0 | Android app only | UI, approvals, status |
| T1 | Termux / Linux userspace | CLI, API, lightweight tools |
| T2 | Android-capable sandbox backend | Isolated process workloads when kernel permits |
| T3 | Local desktop / OCI worker | Heavy builds, tests, containers |
| T4 | Optional remote worker | Explicitly delegated compute |

The tier is selected from measured capabilities; it is not inferred from CPU/RAM alone.

## 8. Architecture decisions

| ID | Decision | Rationale |
|---|---|---|
| JW-ADR-001 | One shared contract set, four independent delivery targets | Avoid divergent APIs without forcing a single deployment |
| JW-ADR-002 | Android remains host for initial MVP; OS R&D runs in parallel | Preserve recoverability and reduce device risk |
| JW-ADR-003 | Loopback-only local API by default | Reduce network attack surface |
| JW-ADR-004 | Deny-by-default; no execution endpoint in V0.1 | Establish security before autonomy |
| JW-ADR-005 | Modular monolith before microservices | Reduce operational overhead and integration cost |

## 9. Non-goals

V0.1 does not implement root access, bootloader unlock, kernel replacement, custom ROM installation, Docker-on-PRoot, KVM, arbitrary shell, package installation, device flashing, GPIO actuation, remote public access or multi-user tenancy.
