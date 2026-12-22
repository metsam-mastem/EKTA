# EKTA Runtime Modes — System Architecture

## 1. System decomposition

The target architecture separates canonical knowledge, derived data, application services, execution services and connectivity.

```mermaid
flowchart TB
  UI[Web / PWA / CLI / Desktop / Android UI]
  API[EKTA Application API]
  CORE[Canonical Knowledge Core<br/>Git + schemas + taxonomy]
  DERIVED[Derived Local Data<br/>SQLite / FTS / vectors / cache]
  POLICY[Capability Policy + Approval]
  BROKER[Execution Broker]
  LOCAL[Local Providers and Tools]
  REMOTE[Remote Providers and Workers]
  SYNC[Sync and Reconciliation]
  EVIDENCE[Evidence and Audit Store]
  UI --> API
  API --> CORE
  API --> DERIVED
  API --> POLICY
  POLICY --> BROKER
  BROKER --> LOCAL
  BROKER --> REMOTE
  LOCAL --> EVIDENCE
  REMOTE --> EVIDENCE
  CORE <--> SYNC
  DERIVED <--> SYNC
  EVIDENCE --> CORE
```

This is a target design, not a diagram of fully implemented components.

## 2. Shared core

The shared core comprises:
- Canonical Git tree and commit history.
- Stable concept/document identifiers.
- Taxonomy and schema registries.
- Source provenance, licensing metadata and evidence references.
- Existing Runtime APIs and repository governance.

A runtime mode may change where computation occurs, but it must not redefine canonical identity or silently fork taxonomy.

## 3. Mode profiles

| Profile | Primary execution | Network policy | Data authority |
|---|---|---|---|
| OFFLINE | Local device/node | Deny external egress by default | Local canonical checkout and its commit |
| ONLINE | Local app plus approved remote services | Allowlist by provider and purpose | Git canonical source; remote data remains external evidence |
| HYBRID | Local-first plus selected remote jobs | Explicit per-adapter policy | Git canonical source plus revisioned local journals |

Mode is selected per deployment and may be overridden per task only through policy. A task requesting a remote capability in OFFLINE mode must fail closed with a clear `BLOCKED` result.

## 4. Service boundaries

- **Knowledge Service:** reads canonical records and validates references.
- **Index Service:** builds FTS/vector/graph projections; indexes are disposable and reproducible.
- **Provider Registry:** describes local and remote inference/research providers.
- **Capability Policy:** checks requested capability, actor, target, scope, risk and approval.
- **Execution Broker:** dispatches only approved jobs to a bounded local process or remote worker.
- **Sync Service:** exchanges immutable changesets and reconciles revisions; it does not overwrite canonical files blindly.
- **Evidence Service:** records inputs, versions, outputs, checksums, timestamps, logs and verification status.

## 5. Provider interface

Every provider adapter must declare:
- Stable ID and semantic version.
- Provider type: `LOCAL_MODEL`, `CLOUD_MODEL`, `WEB_RESEARCH`, `LOCAL_TOOL`, `REMOTE_WORKER`, `SYNC_TRANSPORT`.
- Supported tasks and input/output schemas.
- Network requirement and data-egress classification.
- Supported OS/architecture and runtime dependencies.
- Resource estimates and quotas.
- Credential reference (never raw secret).
- Timeout, cancellation, retry and error semantics.
- Health check and evidence contract.
- License, provenance and compatibility constraints.

Provider selection should be policy-driven and deterministic. Fallback from cloud to local is allowed only when the local provider supports the task and the user/data policy permits it.

## 6. State ownership

| Data | Authority | Replication rule |
|---|---|---|
| Canonical Markdown/YAML/JSON | Git revision | Git branch/commit workflow |
| Local draft | Device workspace | Export changeset; never auto-promote |
| Search index | Local derived store | Rebuild from source |
| Embedding index | Local derived store | Rebuild when model/version changes |
| Job ledger | Runtime node | Event/record replication by contract |
| Credentials | OS credential store/secret manager | Never sync in repository or ordinary file sync |
| Evidence artifacts | Declared evidence store | Hash and provenance required |
| Cache | Device-local | Disposable; no conflict resolution needed |

## 7. Failure behavior

- Provider unavailable: preserve request and return retryable failure or queue only if explicitly configured.
- Network unavailable: continue eligible local operations; do not silently downgrade evidence quality.
- Index corrupted: rebuild from canonical source and report rebuild status.
- Sync conflict: preserve both revisions and emit a conflict record.
- Permission absent: deny execution; a manifest cannot self-authorize.
- Worker lost: mark lease expired, retain job/evidence, and retry only idempotent work.

## 8. Non-goals

This architecture does not propose a new browser engine, replacement Git hosting, unrestricted remote shell, automatic canonical writes, automatic firmware flashing, or a mandatory graph database. Existing subsystem ownership remains authoritative.
