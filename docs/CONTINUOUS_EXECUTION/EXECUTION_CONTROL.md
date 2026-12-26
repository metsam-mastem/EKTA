# PPE Execution Control Specification

**Specification ID:** EKTA-PPE-EXEC-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Run state machine

| State | Meaning | Permitted next states |
|---|---|---|
| CREATED | Objective accepted as a record | INTAKE, CANCELLED |
| INTAKE | Scope, constraints and inputs being resolved | BASELINING, BLOCKED |
| BASELINING | Repository, sources, existing assets and environment inspected | PLANNING, BLOCKED |
| PLANNING | Work packages, dependencies, risks and acceptance criteria prepared | AWAITING_APPROVAL, READY, BLOCKED |
| AWAITING_APPROVAL | Required authorization is pending | READY, CANCELLED, BLOCKED |
| READY | At least one package is eligible | RUNNING, PAUSED_LIMIT, CANCELLED |
| RUNNING | One or more packages hold valid execution leases | VERIFYING, PAUSED, PAUSED_LIMIT, BLOCKED, FAILED |
| VERIFYING | Outputs are checked against acceptance criteria | RUNNING, PACKAGING, BLOCKED, FAILED |
| PACKAGING | Release artifacts and evidence index are assembled | RELEASE_REVIEW, BLOCKED |
| RELEASE_REVIEW | Commercial, security, rights and release gates are evaluated | COMPLETE, BLOCKED, READY |
| PAUSED | Operator or system pause; checkpoint is durable | READY, CANCELLED |
| PAUSED_LIMIT | Resource ceiling reached; checkpoint is durable | READY, CANCELLED |
| BLOCKED | External dependency, approval or policy prevents progress | READY, CANCELLED |
| FAILED | Non-recoverable run failure after bounded recovery | READY only through explicit recovery event, or CANCELLED |
| COMPLETE | All mandatory gates passed with evidence | terminal |
| CANCELLED | Explicitly cancelled; state and artifacts retained | terminal |

Package states are separate from run states: `PENDING`, `READY`, `LEASED`, `RUNNING`, `VERIFYING`, `DONE`, `RETRY_WAIT`, `BLOCKED`, `FAILED`, `CANCELLED`.

## 2. Required work phases

1. **Intake:** normalize objective, identify deliverable type, capture constraints and authorization.
2. **Baseline:** inspect repository, current branch/revision, existing implementations, open changes, tool availability and environment.
3. **Research:** gather primary sources and record provenance, version, date and claim support.
4. **Architecture:** reuse-first design, interfaces, threat model, data model, deployment profile and ADRs.
5. **Planning:** WBS, dependency DAG, parallelism analysis, resource estimate and acceptance matrix.
6. **Implementation:** code/configuration/docs/artifacts in isolated workspaces; additive changes by default.
7. **Verification:** schema, unit, integration, end-to-end, security, performance and compatibility tests as applicable.
8. **Correction:** resolve deviations and repeat affected tests.
9. **Packaging:** reproducible artifacts, manifests, checksums, SBOM where applicable and installation instructions.
10. **Commercial qualification:** customer/use-case, market validation, pricing/cost, licensing, support and operational readiness.
11. **Release review:** human approval for publication, merge or deployment; record release evidence.
12. **Handoff:** update canonical docs, registry, run record and next-run instructions.

Not every task needs every phase; omitted phases must have a recorded rationale and must not be omitted when required by the deliverable.

## 3. Scheduling and parallel execution

Build a directed acyclic dependency graph. A package is eligible only when all required predecessors are DONE and its resource and authorization requirements are satisfied. Parallelize only independent packages. Enforce per-path write locks and a global resource semaphore. Shared canonical files require serialized writes.

Use leases with expiry and heartbeat. A worker that loses its lease cannot commit outputs. A replacement worker must inspect the last checkpoint and artifact digests before taking over. Duplicate submissions are collapsed by idempotency key.

## 4. Retry and recovery

- Retry only operations declared idempotent or protected by an idempotency key.
- Use bounded exponential backoff with jitter and a configurable maximum attempt count.
- Classify errors: transient, permanent, policy-denied, approval-required, resource-limit, data-integrity and unknown.
- For unknown or integrity errors, checkpoint and block pending diagnosis.
- Never retry purchases, publication, deployment, destructive writes or other external side effects without checking the operation ledger and fresh authorization.
- Recovery creates a new event and preserves the failed attempt; it does not erase history.

## 5. Checkpoint policy

Checkpoint after every completed work package, decision, approval, artifact creation, test suite and before any context/session transition. A checkpoint records the exact repository revision, package states, event sequence, active leases, budget counters, artifact digests, open deviations and next eligible actions.

Context compaction is triggered by either a configurable context-usage threshold or a mandatory session boundary. The threshold is provider-specific and must be measured; the default policy is to checkpoint before the model reports that it is near its context limit.

## 6. Completion gates

A mandatory acceptance criterion is one of: `PASS`, `FAIL`, `NOT RUN`, `BLOCKED`. Completion requires every mandatory criterion to be PASS and linked to inspectable evidence. Non-mandatory items may remain open only when explicitly accepted as release limitations.

Commercial release gates include:
- reproducible build and installation/deployment;
- acceptance tests on declared target environments;
- security, privacy, dependency and license review;
- operational monitoring, backup, restore and rollback;
- user/operator documentation and support process;
- cost model, price hypothesis and target customer validation;
- versioned release package and immutable digest.

A plan, prompt, schema or design document is not a commercially complete product.

## 7. Operator controls

Provide pause, resume, cancel, retry, approve, deny, inspect and export operations. Cancellation stops new work and requests cooperative cancellation of active workers; it does not delete records or artifacts. A hard kill is an administrative recovery operation and must be audited.

## 8. Required observability

Every event records run ID, package ID when relevant, event ID, timestamp, actor/worker/model identity, source revision, correlation ID, idempotency key, prior/new state, tool/operation, result classification, evidence references and resource counters. Secrets and raw private payloads must not be copied into general logs.
