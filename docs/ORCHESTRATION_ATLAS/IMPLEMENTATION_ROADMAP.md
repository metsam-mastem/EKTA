# ORCHESTRATION-ATLAS — Implementation Roadmap

**Document ID:** EKTA-OA-ROADMAP-0001  
**Version:** 0.1.0  
**Status:** IN_PROGRESS

## Phase 0 — Repository alignment and research baseline
- Inspect existing EKTA registries, schemas, runtime modules, API routes and tests.
- Map ownership boundaries and identify reusable code.
- Establish terminology, knowledge branches and source register.
- Verify licenses and source status for shortlisted projects.
- Output: reviewed architecture, source matrix and gap register.

## Phase 1 — Plan-only orchestration reference facade
- Reuse the existing Plugin Orchestration planner.
- Add a narrowly scoped cross-domain orchestration profile/manifest only if no canonical equivalent exists.
- Validate workflows and capabilities.
- Expose deterministic plan preview through existing API conventions.
- Add tests for invalid dependencies, cycles, denied capabilities and deterministic waves.
- No task execution.

**Initial implementation started:** a versioned read-only workflow fixture is stored at `examples/orchestration-atlas/readonly-research-workflow.json`. Regression tests validate it against the canonical workflow schema and exercise the existing planner. The expected plan has two deterministic waves; all tasks remain blocked because the caller has no grants. This is intentional and demonstrates deny-by-default behavior.

## Phase 2 — Local job ledger and event journal
- Define job/attempt/event state model.
- Evaluate SQLite against existing runtime patterns.
- Add append-only event history and cancellation metadata.
- Test restart recovery, duplicate events and idempotency.

## Phase 3 — Resource and worker model
- Model CPU, memory, storage, GPU, device and network constraints.
- Add quotas, leases, locks and worker heartbeats.
- Implement local worker execution only after sandbox and authorization controls exist.

## Phase 4 — AI and data adapters
- Add read-only model/provider discovery and capability metadata.
- Integrate agent workflows through existing Agent Ecosystem and Plugin Orchestration.
- Add retrieval/data pipeline adapters behind contracts.
- Evaluate model routing, cost budgets, traceability and evaluation.

## Phase 5 — Workstation and edge federation
- Add authenticated remote worker registration.
- Define offline queue and reconnect semantics.
- Add network partition, duplicate dispatch and remote cancellation tests.
- Keep local control plane operational without cloud connectivity.

## Phase 6 — Hardware, robotics and industrial integration
- Start with read-only inventory and telemetry.
- Add simulation/build adapters before physical operations.
- Require device identity, target binding, safety interlocks, resource locks and explicit approvals for flashing/actuation.
- Validate with hardware-in-loop tests and domain-specific safety review.

## Phase 7 — Adaptive optimization
- Add measured scheduling policies and multi-objective optimization.
- Benchmark against fixed policies.
- Keep automated policy changes in recommendation mode until proven safe.
- Require rollback and bounded exploration.

## Phase exit criteria

A phase is complete only when its requirements, implementation, tests, security review, documentation and evidence are linked. A roadmap item marked planned is not implemented. A passing unit test does not certify external tools or physical hardware.

## Current execution state

- Phase 0: repository baseline inspected; source and architecture seed created.
- Phase 1: initial plan-only fixture and regression tests committed to the feature branch; CI result pending.
- Runtime behavior changes: none; existing planner reused.
- Pull request: draft PR #298.
- Merge: not performed.
