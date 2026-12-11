# KNOT Workflow Specification

## 1. Purpose
Define a declarative, non-executable representation of workflow topology. Runtime execution belongs to existing EKTA orchestration components and requires a separately approved adapter.

## 2. Workflow lifecycle
DRAFT → STRUCTURALLY_VALID → REVIEW_REQUIRED → APPROVED → ADAPTER_READY → EXECUTION_AUTHORIZED.
The validator may report only structural findings. It cannot grant approval or execution authorization.

## 3. Node execution contract (declarative only)
A future executable node contract must define:
- input/output schemas and version;
- capability identifier and permission scope;
- timeout, retry and idempotency policy;
- cancellation and compensation behavior;
- resource limits and isolation profile;
- observability and evidence outputs;
- side-effect classification and approval requirement.

## 4. Branch/join semantics
Fan-out must define whether branches are all-required, any-success, quorum, best-effort or conditional. Join must define aggregation, ordering, duplicate handling, timeout and partial-result behavior.

## 5. Failure semantics
Every edge and node should declare failure propagation, retry eligibility, retry budget, circuit-breaker policy (if relevant), dead-letter/parking behavior and operator escalation. Retries must not duplicate non-idempotent side effects.

## 6. Security constraints
- Default policy is PLAN_ONLY.
- Unknown capabilities are denied.
- No implicit shell, network, filesystem write or credential access.
- Secrets are referenced by opaque identifiers and never embedded in graph files.
- Human approval is required for external side effects unless a separately approved policy says otherwise.
- Every execution must be revision-bound and auditable.

## 7. Acceptance scenarios
1. Missing endpoint: rejected.
2. Duplicate ID: rejected.
3. Unknown edge type: rejected.
4. Unapproved cycle: rejected.
5. Explicit feedback cycle without guard: rejected.
6. Valid acyclic branch graph: accepted structurally.
7. Structurally valid graph: still NOT execution-authorized.
8. Branch timeout or partial failure: runtime behavior must match the declared policy in adapter-level tests.
