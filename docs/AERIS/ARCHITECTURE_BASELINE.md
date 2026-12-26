# AERIS Architecture Baseline

**Document ID:** AERIS-ARCH-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — architecture baseline for review

## 1. Architecture decision principle

AERIS is an integration and assurance layer over EKTA's existing authorities, not a second implementation of every subsystem.

Select the least complex design that satisfies bounded requirements, security constraints, recovery objectives and measurable workload targets. A component is added only when an existing owner cannot meet a documented requirement.

## 2. Logical planes

| Plane | Responsibility | Existing EKTA owner |
|---|---|---|
| Experience | Web, PWA, CLI and mobile interfaces | EKTA Studio / Workbench |
| Intake and context | Objective normalization, source binding, revision identity | Workspace and Knowledge Intelligence |
| Planning | Typed task decomposition and deterministic dependency DAG | Plugin Orchestration |
| Policy | Actor, target, capability, approval and risk decision | Existing capability/policy contracts |
| Execution | Bounded jobs, workers, adapters, leases and cancellation | WBR / Runtime; implementation gap to verify |
| Intelligence | Model routing and specialist profiles | AI Platform Runtime / Agent Ecosystem |
| Data and memory | Canonical records, derived indexes and memory | Existing knowledge and UCM authorities |
| Artifact | Immutable output, manifest, digest and lineage | Existing artifact/evidence contracts |
| Assurance | Verification, validation, independent review and audit | Reference Assurance + test infrastructure |
| Operations | Scheduling, monitoring, recovery, resource/cost limits | Runtime modes and operations |

## 3. Core entities

Conceptual entities only; do not create new canonical schemas before a crosswalk:
- SystemRequirement
- WorkflowDefinition and WorkflowRevision
- TaskDefinition and TaskAttempt
- ExecutionJob and WorkerLease
- PolicyDecision and ApprovalRecord
- EventRecord and StateSnapshot
- SourceSnapshot and InputReference
- Artifact and ArtifactManifest
- VerificationResult and ValidationResult
- RiskRecord and CorrectiveAction

All identifiers, fields and lifecycle enums must be reconciled with existing EKTA schemas before implementation.

## 4. Execution semantics

Planning and execution are separate trust domains.

1. Intake binds request, actor, source revisions and constraints.
2. Validation checks schemas, limits, dependency graph and input integrity.
3. Planner emits a deterministic plan without side effects.
4. Policy engine evaluates the exact operation, actor, target, risk and approval.
5. Scheduler grants bounded leases to eligible workers.
6. Executor invokes only pinned, allowlisted adapters in the declared isolation tier.
7. Worker result is validated against its output contract.
8. Verification evaluates implementation against requirements.
9. Validation evaluates suitability for intended use.
10. Evidence and artifact references are committed with lineage.

## 5. Loop and completion semantics

A continuous workflow is a sequence of bounded, durable cycles—not an unbounded in-memory while loop.

Completion requires all of the following:
- immutable or explicitly revision-bound input scope;
- declared processing-stage set and exclusions;
- no pending, running, retry-waiting or blocked tasks;
- no active worker leases;
- all required outputs present and integrity-checked;
- all mandatory verification checks passed;
- independent completion observer passed;
- completion certificate bound to exact source and workflow revisions.

A new source revision or changed stage definition creates a new run/cycle. It must not retroactively alter a previous completion certificate.

## 6. Persistence and recovery

Separate:
- authoritative job state and transitions;
- append-only event/evidence history;
- idempotency and deduplication records;
- immutable artifacts;
- rebuildable search/vector/graph projections.

A journal is not automatically a recoverable state store. Recovery must define event versioning, replay determinism, checkpoint atomicity, lease expiry, duplicate delivery, side-effect replay prevention and corruption handling.

## 7. Isolation and security

- Deny by default; least privilege.
- No dynamic code execution from registry metadata.
- No untrusted code execution during repository discovery.
- Separate read-only discovery from build/test execution.
- Use isolated workspaces and sandbox tiers.
- No host credential inheritance into workers.
- Egress deny-by-default for untrusted jobs.
- Enforce CPU, memory, disk, process, time and output quotas.
- Require explicit approvals for canonical writes, publication, deployment and device control.
- Preserve cancellation and audit evidence.

## 8. Deployment topology

Initial target: single-host local-first modular runtime with SQLite-backed durable state where justified by existing EKTA contracts. Remote workers and multi-tenant services are later deployment profiles, not MVP prerequisites.

Rust/Python/Web/Android/Windows/Linux adapters are selected by measured workload and existing EKTA compatibility. No language or platform is mandated solely for novelty.

## 9. Architecture decisions still open

- Canonical owner for durable job state and whether WBR's ledger design is the correct extension point.
- Whether RINGFORGE should be absorbed as a bounded discovery adapter or remain a separate domain module.
- Exact worker lease, idempotency and cancellation contract.
- Event schema versioning and checkpoint format.
- Sandbox implementation and isolation tier per risk class.
- Branch protection and required CI gates.
- Performance envelope and resource budget based on representative workloads.
