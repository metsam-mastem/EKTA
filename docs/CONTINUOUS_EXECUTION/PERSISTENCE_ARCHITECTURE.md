# PPE Persistence Architecture

**Architecture ID:** EKTA-PPE-ARCH-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Architectural objective

Prevent project continuity from depending on the lifetime or capacity of a chat transcript. The platform persists execution state outside model context and reconstructs a bounded, relevant context package for each model invocation.

## 2. Logical components

| Component | Responsibility | Reuse / implementation boundary |
|---|---|---|
| Run API / CLI / Studio UI | Create, inspect, pause, resume and cancel runs | Existing EKTA Runtime and Studio surfaces |
| Run Coordinator | State transitions, dependency scheduling, leases and budgets | Extend existing Plugin Orchestration contracts; no parallel scheduler |
| Model Adapter | Provider-neutral model calls, structured output and token accounting | Existing inference/provider adapter layer |
| Context Builder | Query scoped memories and assemble compact context | UCM Context Runtime + DARBAST Context Frame |
| Job Ledger | Transactional run/package state and append-only event journal | Extend WBR persistence; SQLite local-first initially |
| Worker Adapter | Execute bounded work packages | WBR executor adapters; current package_text_files only |
| Workspace Manager | Isolated per-run workspace and source revision pinning | Existing Workbench workspace model |
| Artifact/Evidence Index | Immutable artifact references, digests and test evidence | Existing EKTA artifact/evidence conventions |
| Policy/Approval Adapter | Authorization, quotas and approval binding | Existing EKTA policy and Engineering Fabric |
| Recovery Manager | Expired lease recovery, replay-safe resumption and reconciliation | WBR + orchestration recovery contracts |

## 3. Persistence domains

- **Git repository:** versioned source code, schemas, prompt protocols, architecture, approved plans and reviewed decisions.
- **Transactional job ledger:** mutable run/package state, event journal, leases, idempotency records, resource counters and approval references.
- **UCM:** durable project decisions, episodic execution events, summaries and scoped context records with provenance.
- **Artifact store:** immutable build outputs, logs, test reports, manifests and digests. Large/binary payloads stay out of Git unless explicitly appropriate.
- **Derived indexes:** search/vector/graph projections are rebuildable and never override canonical records.

Private user data, credentials, model prompts containing sensitive material and raw conversation exports MUST NOT be committed to the public repository. Store sensitive data locally or in an authorized encrypted store with retention controls.

## 4. Context window isolation

Before each model call, Context Builder selects only:
1. current objective and immutable constraints;
2. current run state and eligible work package;
3. relevant approved decisions and project memories;
4. source excerpts needed for the current package;
5. latest checkpoint and unresolved deviations;
6. tool capability descriptions and permissions;
7. acceptance criteria and remaining resource budget.

It emits a manifest containing selected record IDs, excluded scopes, source revisions, character/token estimate and content digest. The full transcript is never required for resumption.

After the model call, the adapter validates structured output, stores decisions and artifacts, appends execution events and writes a new checkpoint before scheduling the next package.

## 5. Context compaction algorithm

1. Stop dispatching new packages for the run.
2. Wait for active workers to checkpoint or reach a safe cancellation point.
3. Commit package outputs and evidence references.
4. Append a run checkpoint with monotonic sequence number.
5. Generate a compact handoff projection from canonical records.
6. Validate schema, project scope, digest and source revision.
7. Release the model session and start a new one when required.
8. Reload the compact context and verify the checkpoint before resuming.

Compaction may summarize content, but it must preserve stable references to the original source and evidence. It must not silently discard open risks, failed tests, negative results, approvals or unresolved conflicts.

## 6. Failure domains and recovery

- Model timeout: retain request/idempotency metadata; retry only under policy.
- Provider outage: route to an approved fallback model or pause; never silently change data-sharing policy.
- Worker crash: expire lease, inspect workspace and checkpoint, then resume from last durable boundary.
- Host restart: recover from ledger and immutable artifacts; reconcile in-progress leases.
- Database corruption: restore from verified backup and replay only idempotent journal events.
- Artifact digest mismatch: quarantine artifact and mark the package BLOCKED.
- Context schema/version mismatch: run an explicit migration or fail closed.

## 7. Deployment profiles

- **Offline:** local model adapter, SQLite ledger, local UCM and local artifact store; no network dependency during the declared operation.
- **Hybrid (recommended initial target):** local ledger/workspace/artifacts; selected remote inference through explicit egress policy; local execution remains available.
- **Online:** authenticated remote API, durable queue and isolated workers, encrypted artifact storage, quotas and observability.

Android/Termux should initially be qualified as a control client and small local worker, not assumed to be a reliable always-on scheduler. Background execution, thermal limits, process termination and storage behavior require device-specific tests.

## 8. Security requirements

Least privilege, authenticated APIs, project/tenant scope isolation, secret redaction, encrypted sensitive storage, sandboxed execution, network egress controls, signed/digest-verified artifacts, rate/cost limits and audit events are mandatory before enabling untrusted or remote execution.
