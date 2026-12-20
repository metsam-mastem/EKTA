# EKTA Plugin Adapter Contract

**Version:** 0.1.0  
**Status:** Normative proposal for adapter implementations

## 1. Required interface

Every adapter must implement the following logical operations:

| Operation | Side effects | Required behavior |
|---|---|---|
| `discover` | none | Return stable ID, version, supported platforms and capabilities |
| `inspect` | none | Validate dependencies, license, provenance, schemas and runtime compatibility |
| `plan` | none | Produce deterministic execution preview and resource estimate |
| `authorize` | none | Evaluate a grant issued by the policy service; never accept model-authored approval |
| `execute` | bounded | Execute only the authorized task with least privilege |
| `evaluate` | bounded | Run positive, negative and edge scenarios and return evidence |
| `cancel` | bounded | Stop work and report whether cancellation completed |
| `revoke` | bounded | Invalidate grants and terminate sessions |
| `health` | none | Return readiness and dependency health |

## 2. Request envelope

Every execution request must carry:

- request ID and idempotency key;
- adapter ID and exact version;
- workflow ID, revision and task ID;
- subject and caller identity;
- requested capability;
- resource scope and expected revision;
- input artifact references and SHA-256 digests;
- timeout and resource limits;
- policy decision reference and approval grant reference when required.

The request body must not accept a boolean such as `approved=true` as proof of approval.

## 3. Result envelope

Every result must include:

- request ID, adapter ID and exact version;
- status: `SUCCEEDED`, `FAILED`, `BLOCKED`, `CANCELLED`, or `TIMED_OUT`;
- start/end timestamps and duration;
- structured outputs and artifact references;
- stdout/stderr references only when redacted and policy-permitted;
- error class and retryability;
- evidence records and hashes;
- side-effect summary.

## 4. Policy decision

Use the model:

`Subject + Action + Resource + Context + Policy → Decision`

The decision must include allow/deny, policy version, scope, expiry, constraints, reason code and audit reference. The enforcement point rechecks the grant immediately before each side effect.

## 5. Retry and idempotency

- Read-only operations may retry within a bounded policy.
- Writes require idempotency keys and expected-revision checks.
- Non-idempotent operations must not retry automatically.
- Cancellation and timeout must produce an explicit terminal status.
- Compensation must be defined for reversible multi-step operations.

## 6. Trust and isolation

- Manifests and plugin output are untrusted.
- Do not dynamically import code from manifest values.
- Pin package versions and hashes.
- Untrusted code runs in a restricted subprocess/container with explicit filesystem and network grants.
- Secrets are injected only into the smallest required execution boundary.
- Audit events redact credentials and sensitive file content.

## 7. Approval classes

- Read-only metadata and inspection: no additional approval within declared scope.
- Local source edits: branch-isolated, task-scoped authorization.
- Repository writes, external network writes, account actions and device operations: explicit point-of-action approval.
- Merge, publish, deploy, payment and irreversible delete: separate explicit approval immediately before action.

## 8. Compatibility

Adapters declare host, transport, protocol version, authentication mechanism, platform, architecture, minimum runtime version and known limitations. Compatibility is recorded per tested host/version pair; generic MCP compliance does not prove ChatGPT client compatibility.
