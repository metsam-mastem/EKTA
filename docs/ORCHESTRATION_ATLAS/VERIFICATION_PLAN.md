# ORCHESTRATION-ATLAS — Verification and Test Plan

**Document ID:** EKTA-OA-VP-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Verification objectives

Verify that orchestration definitions are structurally valid, dependency graphs are deterministic, capability policy is enforced, execution state is traceable, failures are contained and no unauthorized side effects occur.

## 2. Test layers

| Layer | Verification target | Evidence |
|---|---|---|
| Static/schema | Manifest and workflow contracts | Schema validation output |
| Unit | DAG, cycle detection, wave planning, policy decisions | Pytest results |
| Integration | Existing plugin registry and planner interfaces | API/service tests |
| Persistence | Job ledger, event ordering, restart recovery | Database test evidence |
| Security | Deny-by-default, path boundaries, privilege escalation | Negative tests and audit logs |
| Reliability | Retry, timeout, cancellation, idempotency, recovery | Deterministic fault-injection tests |
| Compatibility | OS, architecture, tool versions, adapter contracts | Compatibility matrix and CI |
| Performance | Planning latency, throughput, memory and CPU | Reproducible benchmark |
| Hardware safety | Device identity, interlock, authorization, lockout | Hardware-in-loop procedure; initially NOT RUN |
| End-to-end | Plan-only user journey and later approved execution | Run ID, logs and evidence bundle |

## 3. Mandatory invariants

1. Registry entry alone never enables execution.
2. Missing capability grant results in denial.
3. A workflow with an unknown dependency is rejected.
4. A cyclic graph is rejected.
5. Independent tasks produce deterministic execution waves.
6. Side-effecting tasks are not automatically retried without idempotency/compensation policy.
7. Cancellation reaches all cancellable child tasks.
8. Every transition records actor, timestamp, workflow revision and reason.
9. Concurrent conflicting writes are serialized or rejected.
10. Untrusted adapter output cannot modify policy or grant permissions.
11. Physical device-control and firmware-flash actions remain disabled until safety review and explicit authorization.
12. A missing test result is NOT_RUN, never PASS.

## 4. Test data and fault scenarios

- Empty workflow and empty task list.
- Duplicate task IDs.
- Missing dependency references.
- Self-dependency and multi-node cycles.
- Multiple valid topological orders.
- Unsupported plugin/capability pair.
- Disabled/research-only plugin.
- Expired or absent approval.
- Retry after worker crash.
- Duplicate event delivery.
- Timeout during execution.
- Cancellation during child execution.
- Partial output and malformed result schema.
- Concurrent attempts to mutate one canonical resource.
- Resource exhaustion and quota violation.
- Network partition during remote execution.
- Device disconnect and unsafe interlock state.

## 5. Acceptance gates

### Gate A — Documentation and model
- Scope and ownership boundaries reviewed.
- Existing EKTA services mapped.
- Tool claims linked to primary sources.
- No duplicate taxonomy or registry created.

### Gate B — Plan-only reference implementation
- Existing plugin planner reused.
- Deterministic planning tests pass.
- API exposes preview only.
- No execution side effects.
- Security negative tests pass.

### Gate C — Local job ledger
- Durable state and append-only event history.
- Restart recovery verified.
- Idempotency behavior tested.

### Gate D — Controlled adapter execution
- Allowlisted adapters only.
- Sandboxing and resource limits.
- Explicit approvals and cancellation.
- Independent security review.

### Gate E — Edge and hardware
- Device identity and exclusive locks.
- Physical interlocks and fail-safe behavior.
- Hardware-in-loop evidence.
- No general workflow engine in a hard real-time safety loop.

## 6. Repository test workflow

Before behavior changes, inspect the existing Python test layout, fixtures, CI and project commands. Follow red-green-refactor: add a test that fails for the intended behavior, implement the smallest change, refactor, run focused tests and then the full repository suite. Documentation-only commits do not imply runtime test execution.

## 7. Reporting format

Every test report records: test ID, requirement ID, environment, tool/version, exact command or procedure, start/end time, result, logs/artifact references, commit SHA and reviewer.

Allowed statuses: PASS, FAIL, BLOCKED, NOT_RUN. PASS requires a reproducible result and retained evidence.
