# PPE Implementation Plan

**Plan ID:** EKTA-PPE-PLAN-0001  
**Version:** 0.1.0  
**Status:** IN PROGRESS — initial durable ledger library added; integration and verification remain open

## 1. Reuse-first implementation sequence

| Phase | Scope | Primary existing owner | Exit evidence |
|---|---|---|---|
| P0 — Contract alignment | Map WBR, UCM, DARBAST, orchestration, EEF, evidence and Studio contracts; approve ADR | Architecture / subsystem owners | Crosswalk, no duplicate ownership, approved ADR |
| P1 — Durable run ledger | Add run/package/event/checkpoint records, migrations and idempotency | WBR runtime | Transaction, replay, migration and corruption tests |
| P2 — Resume coordinator | State machine, leases, dependency scheduler, pause/resume/cancel | Plugin Orchestration + WBR | Crash recovery, lease expiry and duplicate submission tests |
| P3 — Context adapter | UCM/DARBAST scoped context assembly, compaction and digest verification | UCM | Scope isolation, budget, freshness and handoff tests |
| P4 — Model loop | Provider-neutral structured planning/execution/review calls | Inference adapters | Provider timeout/fallback, token accounting and schema tests |
| P5 — Worker isolation | Bounded local process/container/remote worker adapters | WBR | Sandbox, egress denial, quotas and hostile-input tests |
| P6 — Operator interface | Run dashboard, event timeline, approvals and recovery controls | EKTA Studio | UI/API contract and accessibility tests |
| P7 — Product qualification | Packaging, installation, backup/restore, security, cost and commercial validation | Runtime Modes / Release | Release acceptance matrix and independent review |

## 2. Minimum viable vertical slice

The first runtime release should support one local project and one bounded operation family:
- create a run from a validated objective;
- generate a WBS and dependency DAG;
- persist run state and checkpoints in SQLite;
- execute only enabled WBR operations;
- restart the process and resume from a checkpoint;
- create a compact UCM context package for a new model session;
- verify outputs against explicit criteria;
- export a run report and evidence manifest.

Do not enable arbitrary shell execution, autonomous repository publication or production deployment in this slice.

## 3. Required test scenarios

1. Context boundary: a run resumes after a fresh model session with no transcript dependency.
2. Process restart: kill the coordinator after checkpoint; restart and recover exact package state.
3. Duplicate request: same idempotency key does not create duplicate work or side effects.
4. Lease expiry: stale worker cannot commit after takeover.
5. Dependency ordering: downstream package cannot start before predecessors are DONE.
6. Parallel writes: conflicting file paths are serialized or rejected.
7. Context budget: oversized retrieval is bounded and exclusions are recorded.
8. Scope isolation: one project's context never leaks into another project.
9. Model outage: provider failure results in safe pause/fallback, not lost state.
10. Resource limit: budget exhaustion checkpoints and enters PAUSED_LIMIT.
11. Artifact integrity: digest mismatch blocks packaging/release.
12. Approval boundary: unapproved external side effect is denied.
13. Recovery replay: non-idempotent operations are not repeated automatically.
14. Completion gate: any mandatory NOT RUN, FAIL or BLOCKED criterion prevents COMPLETE.
15. Commercial gate: release cannot be called commercial-ready without required operational, rights, cost and customer evidence.

## 4. Release maturity

- **Specification:** architecture, schemas and prompt reviewed.
- **MVP:** one local end-to-end vertical slice passes the scenarios relevant to the declared scope.
- **Beta:** multiple model providers, worker isolation, recovery drills and operator controls verified.
- **Commercial candidate:** install/upgrade/rollback, security review, support runbooks, cost controls and customer validation completed.
- **Commercial release:** approved release artifact, reproducible evidence, license and rights review, published documentation and support/incident process.

Each level requires exact commit, test run and evidence links. No level is inferred from documentation completeness.


## 5. Implementation checkpoint — feature branch

- Added `runtime/ekta_runtime/wbr_ledger.py`: SQLite-backed run aggregate persistence, append-only event sequencing, idempotent submission, guarded state transitions and digest-verified checkpoints.
- Added `tests/test_wbr_ledger.py`: creation, idempotency, state-transition, checkpoint restart/readback, digest-tamper and missing-record cases.
- Implementation scope is intentionally limited to persistence primitives. It does not execute work packages, schedule workers, call models, expose a public API, or authorize side effects.
- Test execution and exact-head CI: NOT RUN at the time of this checkpoint.
- Next: run focused tests; add migration/lease/recovery coverage; connect the ledger through WBR API and the existing Plugin Orchestration planner; then add UCM/DARBAST context assembly.
