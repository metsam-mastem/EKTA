# JARYAN Workstation — Work Breakdown Structure

**Document ID:** EKTA-WBS-JW-0001  
**Version:** 0.1.0

## Work packages

| WBS | Work package | Deliverable | Dependency | Exit criteria | State |
|---|---|---|---|---|---|
| 1.0 | Product baseline | Product charter and scope | None | Fixed configuration and exclusions | IMPLEMENTED |
| 1.1 | Repository integration | EKTA subsystem boundary and branch | 1.0 | Additive paths; no unrelated changes | IN_PROGRESS |
| 1.2 | System architecture | Planes, components, topology, lifecycle | 1.0 | Architecture reviewed | IMPLEMENTED |
| 1.3 | API contracts | OpenAPI behavior and JSON schemas | 1.2 | Contract tests pass | IMPLEMENTED (initial) |
| 1.4 | Security model | Threats, trust boundaries, policy | 1.2 | Deny-by-default controls testable | IMPLEMENTED (initial) |
| 1.5 | Linux Runtime MVP | Local API and policy planner | 1.3, 1.4 | Local tests pass; loopback default | IMPLEMENTED (initial) |
| 1.6 | CI/CD | Static checks, tests, artifact evidence | 1.5 | CI green on supported Python matrix | IMPLEMENTED (workflow added) |
| 2.0 | Device audit | Read-only capability inventory | 1.0 | Device facts and limitations evidenced | PARTIAL |
| 2.1 | Android Control App | Native UI, pairing, approvals | 1.3, 1.4 | Signed debug build and acceptance tests | PROPOSED |
| 2.2 | Web Workbench | Local web UI | 1.3, 1.4 | Browser tests, no direct privileged access | PROPOSED |
| 2.3 | Workspace service | Workspace isolation and safe file operations | 1.4, 1.5 | Path/symlink tests and recovery tests | PROPOSED |
| 2.4 | Execution broker | Allow-listed process execution | 1.4, 2.3 | Isolation and authorization verified | BLOCKED |
| 2.5 | Sandbox adapters | Backend capability detection | 2.4 | Backend-specific integration tests | PROPOSED |
| 2.6 | MCP gateway | Typed tools with per-tool grants | 1.4, 2.4 | Denial and authorization tests | PROPOSED |
| 3.0 | OS feasibility | Boot/kernel/DT/firmware research | 2.0 | Source-backed compatibility dossier | IN_PROGRESS |
| 3.1 | OS build environment | Reproducible build pipeline | 3.0 | Reproducible artifact and provenance | PROPOSED |
| 3.2 | OS runtime prototype | Non-flashing emulator/VM prototype | 3.1 | Boot and smoke evidence off-device | PROPOSED |
| 3.3 | Device port | Device-specific porting | 3.2 | Separate explicit approval and recovery plan | BLOCKED |
| 4.0 | Release engineering | Versioning, SBOM, checksums, release notes | 1.6, target gates | Signed artifacts and rollback plan | PROPOSED |

## Delivery increments

### Increment A — Safe control-plane MVP
- Product and architecture documents.
- Local read-only API.
- Deny-by-default policy planner.
- Contract and regression tests.
- CI workflow.

### Increment B — Local workspace and observability
- Read-only device profile.
- Workspace inventory and snapshots.
- Audit event persistence.
- No arbitrary command execution.

### Increment C — Controlled execution
- Capability broker, short-lived grants, process allowlist, sandbox adapter.
- Explicit human approval for sensitive actions.
- Red-team and resource-limit tests.

### Increment D — Delivery surfaces
- Android app and Web Workbench against the same API contracts.
- Independent build and release pipelines.

### Increment E — Parallel OS track
- Compatibility research, reproducible build and emulator validation.
- Device porting remains gated and separate.

## TEIR gate

Every work package follows: TEST → EVALUATE → IDENTIFY DEVIATION → CORRECT → RETEST → RE-EVALUATE. A work package cannot be promoted on documentation alone when its exit criteria require executable evidence.
