# EKTA Persistent Project Execution (PPE)

**Capability ID:** EKTA-CAP-PPE-0001  
**Version:** 0.1.0  
**Status:** PARTIAL IMPLEMENTATION — durable run-ledger library added; API/worker integration and end-to-end recovery NOT RUN  
**Owner boundary:** WBR execution, UCM context/memory, Plugin Orchestration, EKTA Evidence and existing policy controls

## 1. Purpose

Persistent Project Execution (PPE) makes a long-running project independent of any single chat session or model context window. A user submits one bounded objective. EKTA records the objective, decomposes it into verifiable work packages, executes eligible work through the existing Workbench Runner (WBR), persists checkpoints and evidence, rebuilds a small context package when a model session is renewed, and resumes unfinished work.

PPE is a capability assembled from existing EKTA owners. It is **not** a competing workflow engine, memory database, agent registry, or artifact store.

## 2. Existing subsystem reuse

| Concern | Canonical EKTA owner | PPE integration |
|---|---|---|
| Bounded artifact execution | [WBR](../WBR/README.md) | Submit validated task contracts and collect artifacts |
| Durable project memory and scoped context | [UCM](../UCM/README.md) | Store events, decisions, context records and compact context bundles |
| Context frame semantics | DARBAST | Resolve relevance, scope and freshness |
| Workflow dependencies and agent routing | Plugin Orchestration / existing workstream registries | Reuse DAG, agent and capability declarations |
| Cross-subsystem contracts | [Engineering Fabric](../../architecture/engineering-fabric/README.md) | Typed adapters and authorization boundaries |
| Evidence and verification | Existing EKTA evidence conventions | Attach exact revisions, commands, results and digests |
| Runtime deployment | [Runtime Modes](../RUNTIME_MODES/README.md) | Offline, hybrid and online profiles |

The current WBR executor is limited to bounded text-file packaging. A local SQLite run-ledger library now persists run aggregates, append-only events, idempotency keys and digest-verified checkpoints. API integration, leases/worker scheduling, general execution adapters, autonomous model loop and production service remain unimplemented.

## 3. Product boundaries

PPE consists of three separately usable deliverables:

1. **Prompt Protocol:** reusable instructions that cause a model to plan, checkpoint, resume and verify without treating chat history as the source of truth.
2. **Execution Control Specification:** run state machine, work breakdown, dependency scheduling, retry policy, completion gates, cancellation and approval rules.
3. **Persistent Runtime Platform:** durable job ledger, UCM context adapter, WBR executor adapters, artifact/evidence references, model-provider adapters and operator interface.

A prompt alone cannot create background execution. The runtime must own scheduling, persistence, credentials, worker lifecycle and model API calls.

## 4. End-to-end lifecycle

`SUBMIT → INTAKE → BASELINE → PLAN → APPROVAL → EXECUTE → VERIFY → PACKAGE → RELEASE_REVIEW → COMPLETE`

For each work package:

`READY → LEASED → RUNNING → CHECKPOINTED → VERIFYING → DONE | RETRY_WAIT | BLOCKED | FAILED`

A model context reset is an ordinary lifecycle event:

`CHECKPOINT → COMPACT → NEW_SESSION → RESTORE_CONTEXT → RESUME`

The durable run record and artifacts—not the transcript—determine what has actually happened.

## 5. Completion contract

A run may be marked `COMPLETE` only when all mandatory acceptance criteria are mapped to evidence and all required work packages are terminal-success states. Commercial completion additionally requires, where applicable:

- working product build and reproducible installation/deployment;
- functional, integration, regression and security tests;
- documented operational limits and recovery behavior;
- user documentation and support/runbook;
- license, dependency and third-party rights review;
- pricing, cost model, target customer and delivery model;
- release artifact, digest, version and rollback/upgrade instructions.

If a required capability cannot be executed because of missing credentials, unavailable infrastructure, cost limits, unsupported hardware or approval, the run remains `BLOCKED` or `PARTIAL`; it must not be presented as complete.

## 6. Resource and safety limits

“Continue until complete” means continue across resumable worker/model sessions while authorized resources and policy limits remain available. It does not mean an unbounded infinite loop.

Every run requires configurable limits for wall-clock time, model/API spend, token usage, worker concurrency, CPU, memory, storage, retries and external network access. Reaching a limit triggers a durable checkpoint and `PAUSED_LIMIT`, not loss of state or silent overrun.

External publication, production deployment, purchases, destructive changes, secret access, account changes and other consequential side effects require explicit policy authorization and, where configured, fresh human approval.

## 7. Maturity and verification

- Architecture and prompt files: proposed in this change.
- Runtime orchestration integration: NOT RUN.
- Model-provider loop: NOT RUN.
- Cross-session recovery drill: NOT RUN.
- Commercial release qualification: NOT RUN.

See [Prompt Protocol](PROMPT_PROTOCOL.md), [Execution Control](EXECUTION_CONTROL.md), [Persistence Architecture](PERSISTENCE_ARCHITECTURE.md), [Implementation Plan](IMPLEMENTATION_PLAN.md), [run schema](../../schemas/ppe/run-record.schema.json) and the [Repository Integration & Coherence Crosswalk](REPOSITORY_COHERENCE_CROSSWALK.md).


## 8. Repository integration

PPE is integrated through existing canonical owners; it is not a standalone execution island. The [Repository Integration & Coherence Crosswalk](REPOSITORY_COHERENCE_CROSSWALK.md) records ownership, overlap decisions, canonical paths, data/control flow and the repository-consolidation work packages. Repository-wide inventory and duplicate adjudication reuse the existing [audit execution plan](../audits/EKTA_REPOSITORY_AUDIT_EXECUTION_PLAN_2026-12-20.md).
