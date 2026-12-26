# WBR Architecture

**Status:** PROPOSED target architecture; bounded packaging adapter IMPLEMENTED.

## 1. Design constraints

1. Reuse EKTA's canonical workspace, plugin, capability, workflow, evidence and artifact contracts.
2. Keep the model outside the trusted execution boundary. Model output is untrusted data.
3. Separate planning from execution. The model emits a task contract; WBR validates and executes only enabled operations.
4. Use one shared contract across offline, hybrid and online profiles.
5. Start with a modular service boundary. Extract queue, workers or storage services only when measured scale or isolation requires it.
6. No shell execution in the first vertical slice.

## 2. Logical components

| Component | Responsibility | Reuse boundary |
|---|---|---|
| Model Adapter | Convert provider output to WBR task contract | EKTA inference adapters |
| Gateway | Authenticate model/client and validate request | EKTA FastAPI |
| Contract Validator | Schema, bounds, paths and capability validation | JSON Schema + canonical capabilities |
| Job Ledger | Durable run aggregate state, idempotency, events and checkpoints | `WBRRunLedger` SQLite library; job leases/worker queue remain planned |
| Scheduler | Dependency ordering, concurrency and cancellation | Plugin Orchestration DAG |
| Workspace Manager | Per-job isolated working directory and cleanup | Universal Workbench workspace model |
| Executor Adapter | Bounded local/container/remote execution | OpenSandbox / Podman / process adapters |
| Artifact Registry | Immutable artifact references and retention | EKTA artifact/evidence policy |
| Evidence Collector | Logs, test output, tool versions and digests | EKTA evidence schema |
| Approval Gate | Fresh approval bound to target, operation and revision | Existing EKTA policy |
| Model Result Adapter | Return status and artifact references to model | OpenAPI/MCP adapters |

## 3. Request lifecycle

`RECEIVE → AUTHENTICATE → VALIDATE → CLASSIFY → AUTHORIZE → PLAN → LEASE → EXECUTE → VERIFY → PACKAGE → RECORD → RETURN`

Every state transition must be durable and attributable. A timeout or worker crash must not silently convert a partial output into PASS.

## 4. Execution isolation tiers

- Tier 0: deterministic in-process transformations over bounded data (current implementation).
- Tier 1: unprivileged subprocess with fixed executable allowlist, isolated worktree, no inherited secrets, strict timeout and resource limits.
- Tier 2: rootless OCI container with read-only base image, disposable writable layer, no host socket, dropped capabilities, seccomp and egress deny-by-default.
- Tier 3: microVM or hardened remote sandbox for hostile multi-tenant code.

Do not expose Tier 1 or Tier 2 as equivalent to a microVM. Docker daemon socket access is effectively host control and is prohibited inside job containers.

## 5. Model-to-runner interface

The model sends only a schema-valid task, selected inputs, requested operation and acceptance criteria. The server independently resolves permissions and resource limits. A caller-provided approval ID or capability name is never an authorization grant.

The response contains job identity, terminal status, artifact references, SHA-256, environment identity, diagnostics and evidence references. Credentials and private payloads are excluded from model-visible logs.

## 6. State and persistence

- Git: source, contracts, deployment recipes, versioned workflows and decisions.
- SQLite: local PPE run aggregate, idempotency records, append-only event journal and digest-verified checkpoints (`WBRRunLedger`); per-job leases and distributed queue remain planned.
- Filesystem/object store: artifacts addressed by digest.
- Model context: only task-relevant summaries and explicit artifact references.
- Remote services: optional adapters; not canonical for local projects.

## 7. Failure and recovery

Jobs use explicit states: `QUEUED`, `VALIDATING`, `READY`, `RUNNING`, `VERIFYING`, `PACKAGING`, `PASS`, `FAIL`, `BLOCKED`, `CANCELLED`, `NOT_RUN`. Retry only idempotent steps, with bounded attempts and recorded cause. Restore must not replay side effects.


## 8. Implemented persistence boundary

`runtime/ekta_runtime/wbr_ledger.py` implements the first local persistence slice for PPE run aggregates. It is intentionally separate from the bounded ZIP packaging operation in `wbr.py`: the ledger stores run state and references, while WBR packaging stores artifact bytes. It does not claim that a package was executed or verified. The API adapter, worker lease/fencing model, queue and end-to-end recovery remain unimplemented until their contracts and tests are accepted.
