# FLUJO Integration Architecture

## 1. System boundary

```text
EKTA interfaces / Studio / CLI
          |
          v
EKTA orchestration and policy gate
          |
          +---- Identity / authorization / approval
          |
          +---- Evidence + provenance + canonical registry
          |
          v
FLUJO Adapter (versioned contract)
          |
          +---- health / capability discovery
          +---- flow invocation
          +---- run status / result retrieval
          +---- human approval handoff
          |
          v
FLUJO Runtime (separate process / deployment)
          |
          +---- model providers
          +---- MCP servers
          +---- tools / connected services
```

## 2. Ownership

| Concern | Canonical owner |
|---|---|
| Taxonomy, knowledge records, graph and provenance | EKTA |
| User identity, EKTA roles and policy | EKTA |
| Approval policy and audit record | EKTA |
| Flow execution and run-local state | FLUJO |
| Model provider credentials | Dedicated secret store; never copied into knowledge records |
| MCP process lifecycle | FLUJO, constrained by EKTA deployment policy |
| Cross-system execution trace | EKTA integration ledger, with FLUJO run IDs as external references |

## 3. Adapter contract

The adapter must expose a stable, transport-neutral contract. The following operations are proposed and must be mapped to verified FLUJO API routes before implementation:

- `health()` → runtime identity, version and readiness;
- `capabilities()` → supported flow, model, MCP and approval features;
- `invoke(flowRef, input, policyContext)` → external run identifier;
- `getRun(runId)` → state, outputs, errors and timestamps;
- `cancelRun(runId)` → cancellation request;
- `resumeHumanTask(taskId, decision)` → approved/rejected/answered continuation.

Do not assume these exact route names exist in FLUJO. Contract mapping requires inspection of the shipped API reference and live OpenAPI/route inventory for the pinned release.

## 4. Execution lifecycle

1. EKTA validates caller identity, requested capability, input schema and policy.
2. EKTA creates an immutable execution intent with correlation ID and provenance.
3. Adapter validates runtime health and compatibility.
4. FLUJO executes only the authorized flow and configured tool scope.
5. Any high-impact operation pauses for EKTA approval before the tool executes.
6. Adapter records FLUJO run/task IDs and retrieves completion or failure.
7. EKTA validates output schema, records evidence and closes the execution ledger.
8. Retry is idempotent and keyed by the EKTA correlation ID; never blindly repeat a non-idempotent external action.

## 5. Deployment profiles

| Profile | Intended use | Constraints |
|---|---|---|
| Local private | Single operator on a workstation | Loopback binding, encrypted local data, reviewed MCP |
| Isolated worker | Controlled server-side execution | Container profile, owner auth, network egress policy, secrets isolation |
| Public/team | Not currently accepted | Blocked until multi-user authorization and independent security acceptance are proven |

## 6. Failure handling

- Runtime unavailable: bounded retry, then BLOCKED; preserve request and evidence.
- Version mismatch: fail before invocation.
- Unknown flow or capability: reject before sending data.
- Approval timeout: fail closed; timeout is not consent.
- Duplicate callback: idempotent state transition.
- Partial external execution: mark outcome UNKNOWN until reconciled; do not auto-repeat side effects.
- Output schema failure: quarantine result and require correction/review.
- Adapter errors: preserve redacted diagnostics and correlation IDs.

## 7. Data handling

Only the minimum input required by a flow may leave EKTA. Apply field-level classification and redaction before adapter calls. Secrets are references to a secret store, never serialized into flow inputs or logs. Store only run identifiers, bounded metadata and approved evidence in EKTA.

## 8. Compatibility

Each adapter release must declare:
- supported FLUJO version range;
- verified API route and schema snapshot;
- authentication method and scope;
- supported run states and transitions;
- timeout, retry and idempotency behavior;
- security profile and deployment profile;
- conformance-test evidence.

A version upgrade is blocked until adapter conformance and regression tests pass.
