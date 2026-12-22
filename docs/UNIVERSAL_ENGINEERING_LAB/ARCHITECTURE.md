# UEIL System Architecture

**Status:** PROPOSED  
**Version:** 0.1.0  
**Style:** Local-first modular core, adapter-based integration, distributed execution by explicit policy  
**Canonical authority:** EKTA Git repository and declared project artifact stores

## Principles

1. Preserve EKTA Shared Knowledge Control Plane and modular-monolith boundary.
2. Integrate through contracts and adapters; do not duplicate registries, graph stores, identity or orchestration.
3. Keep local operation useful without internet.
4. Separate planning, authorization, approval and physical execution.
5. Keep hardware safety interlocks independent of AI and network services.
6. Treat simulation as model prediction, not physical proof.
7. Trace outputs to inputs, tools, versions, configuration and evidence.
8. Integrate mature open-source or vendor-native engines rather than reimplementing them.
9. Extract services only for demonstrated isolation, scaling, ownership or deployment needs.
10. Make resource use, license, privacy, cost and recovery explicit.

## Logical architecture

The user interfaces (web, desktop, mobile, CLI and XR) connect to existing EKTA workspaces and runtime. UEIL domain modules provide project context, capability catalog, device catalog, adapter integration, job planning, execution requests, evidence binding and telemetry projections. Replaceable engines include AI runtimes, CAD/EDA/CAE, simulation, compilers, fabrication and robotics. Workloads run on workstation, GPU, edge, instrument and optional cloud nodes. Existing EKTA identity, taxonomy, graph, provenance, governance and orchestration remain the shared foundations.

## Module responsibilities

| Module | Responsibility | Must not own |
|---|---|---|
| Project context | Requirements, constraints, revisions and project links | Duplicate canonical concepts |
| Capability catalog | Discoverable operation descriptions | Authorization grants |
| Device catalog | Device identity, interfaces, health and calibration metadata | AI-derived safety decisions |
| Adapter layer | Protocol translation and normalized operations | Unbounded host access |
| Job planner | Dependency graph, resource estimate and execution plan | Direct physical actuation |
| Policy integration | Evaluate principal, capability, scope and approval | Tool-specific calculations |
| Execution broker | Dispatch approved bounded operations | Self-granted permissions |
| Toolchain adapters | Invoke supported tools | Canonical EKTA knowledge ownership |
| Evidence binding | Link hashes, logs, measurements and revisions | Alter source evidence |
| Telemetry projection | Health and resource observations | Uncalibrated measurement claims |

## Execution state machine

DRAFT → PLANNED → POLICY_CHECKED → AWAITING_APPROVAL → AUTHORIZED → QUEUED → RUNNING → SUCCEEDED / FAILED / CANCELLED / TIMED_OUT. Additional states: REJECTED, BLOCKED and INDETERMINATE. Every transition records actor, timestamp, policy version, job ID, target, input revision and outcome. Emergency stop and hardware interlocks are out-of-band controls.

## Cross-cutting contracts

- Stable project and artifact identifiers from existing EKTA conventions.
- Capability descriptor with version, inputs, outputs, preconditions, effects and risk.
- Device descriptor with manufacturer/model/revision, interfaces and evidence.
- Adapter descriptor with version, supported operations, OS, dependencies and license.
- Job manifest with immutable inputs, target, resource limits, timeout and expected outputs.
- Approval record bound to exact job digest and target.
- Evidence manifest with hashes, provenance, calibration and test environment.
- Compatibility and deprecation declarations.

EEF in PR #93 is a Draft proposal. UEIL contracts must be reconciled with it after approval; this proposal does not claim EEF adoption.

## Canonical and derived data

| Data | Authority |
|---|---|
| Requirements, ADRs, schemas and catalogs | EKTA Git |
| Native CAD/EDA/CAE project files | Project-controlled Git or versioned artifact store |
| Large datasets and outputs | Content-addressed artifact store; manifests in Git |
| Device runtime state | Local runtime state store; non-canonical |
| Search, vector and telemetry indexes | Rebuildable derived data |
| External vendor project state | External source; EKTA stores references, hashes and imported evidence |
| Approval and execution events | Append-only audit/event record |

No cache or index may be the only copy of canonical data.

## Failure behavior

No network: local jobs continue only if dependency closure is local. No AI model: deterministic/manual workflows remain available. Adapter unavailable: block operation. Calibration unknown: do not claim calibrated acceptance. Storage pressure: stop artifact-producing jobs before evidence loss. Node disconnect during actuation: local controller enters independently defined safe state. Cloud unavailable: cloud-only jobs remain blocked or are re-planned with approval. Incomplete telemetry: report unknown state.

Start within existing EKTA modular architecture. Isolate workers when they create a real privilege or resource boundary. Kubernetes is not a prerequisite for personal or single-node deployment.
