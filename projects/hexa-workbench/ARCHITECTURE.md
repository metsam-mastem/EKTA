# HEXA System Architecture

## 1. Logical decomposition

```mermaid
flowchart TB
  UI[HEXA HTML / PWA]
  API[EKTA Runtime API]
  MOUNT[Local Mount Overlay]
  HEALTH[Resource Health Monitor]
  CONTEXT[UCM / Knowledge Intelligence]
  PLANNER[Plugin Orchestration DAG Planner]
  POLICY[Existing Capability / Approval Policy]
  EWAR[EWAR Read-only Facade]
  SOURCE[SOURCE / RAKE]
  VAULT[Offline Vault / EAIR]
  ADAPTERS[Browser / Desktop / Android / Linux / Remote Adapters]
  WORKERS[WBR / UAPGE / JAF / Domain Engines]
  MODELS[Optional Model Gateway]
  EVIDENCE[Canonical Evidence / Audit]
  UI --> API
  API --> MOUNT
  API --> EWAR
  MOUNT --> HEALTH
  HEALTH --> PLANNER
  CONTEXT --> PLANNER
  PLANNER --> POLICY
  POLICY --> ADAPTERS
  ADAPTERS --> WORKERS
  WORKERS --> EVIDENCE
  SOURCE --> VAULT
  VAULT --> CONTEXT
  PLANNER -. on-demand planning only .-> MODELS
  HEALTH --> EVIDENCE
```

HEXA is the experience and integration surface. It does not own parallel registries, RAG, model gateway, acquisition engine, workflow planner, artifact store or execution broker.

## 2. Canonical service ownership

| Responsibility | Canonical owner | HEXA role |
|---|---|---|
| Browser UI and local API | EKTA Runtime API | Serve HEXA at `/hexa/` |
| Capability discovery | EWAR / UEIL | Read-only projection |
| Plugin/agent identity | Plugin Orchestration / Agent Ecosystem | Display canonical IDs and maturity |
| Workflow planning | Plugin Orchestration | Submit task graph and show deterministic plan |
| Source acquisition | SOURCE / RAKE | Trigger reviewed acquisition workflow |
| Asset identity and verified storage | EAIR / Offline Vault | Browse references and availability |
| Context retrieval | UCM / Knowledge Intelligence | Request bounded, provenance-linked context |
| Android file access | Termux MCP Bridge | Use scoped filesystem adapter |
| Artifact/build operations | WBR / UAPGE / JAF / domain engines | Dispatch to canonical owner adapters |

## 3. Startup sequence — non-blocking

1. Load the HTML shell and local configuration immediately.
2. Load the last known mount-health snapshot.
3. Render the UI without waiting for any external drive, file, model, repository or provider.
4. Start bounded asynchronous checks for configured mount roots.
5. Update global degradation status and per-mount state.
6. Resolve task dependencies and expose available capabilities.
7. Continue independent work when a mount or source is unavailable.

A timeout, disconnected disk, denied permission or malformed optional mount record must not crash the shell. Invalid records are isolated and reported; valid records remain usable.

## 4. Mount and resource model

HEXA's portable manifest describes mount roots, not source content. SOURCE and EAIR remain authoritative for external source and asset identity. A mount has a stable `mount_id` independent of a platform-specific path. Platform handles and grants remain local runtime state.

Adapters:
- browser-granted directory handle;
- desktop filesystem;
- Android Storage Access Framework;
- explicitly allowlisted Termux path;
- Linux mount;
- network share;
- pinned Git worktree.

The browser cannot freely inspect arbitrary disk paths. It requires user-granted handles and browser support. Desktop/Android/Linux adapters provide native access only after installation and permission grant. Static HTML cannot bypass these platform boundaries.

## 5. Dependency semantics

Each workflow task declares:
- `required_resources[]`: unavailable dependencies block this task only;
- `optional_resources[]`: continue with reduced context/capability;
- `fallback_policy`: `NONE`, `APPROVED_LOCATION`, or `APPROVED_PROVIDER`;
- `minimum_integrity`: hash/signature/revision requirements;
- `degradation_policy`: whether reduced-quality execution is permitted.

The existing Plugin Orchestration planner validates task dependencies and produces deterministic parallel waves. It does not itself execute code. A general execution broker remains a separate implementation gap; HEXA must not claim scheduler functionality until the broker is implemented and tested.

## 6. Health monitoring and UI semantics

Global state is derived from mount health and active task impact:
- **Normal:** no active required-resource faults.
- **Degraded:** one or more configured optional mounts are missing/offline/stale, but no current critical task is blocked.
- **Action required:** an enabled task has an unavailable required dependency or missing permission.
- **Integrity incident:** hash/signature mismatch; affected content is quarantined.

The interface must use more than color: persistent banner, text label, icon, affected-resource count, timestamp and direct remediation action. Use consistent tokens:
- normal: neutral/green;
- degraded: amber;
- action required: orange;
- integrity incident: red.

Persist unresolved alerts across restarts. Do not clear an alert merely because it was acknowledged; clear only after a successful recheck or documented waiver.

## 7. Storage and indexing

- Canonical external metadata: SOURCE manifests and EAIR asset records.
- Mount overlay: versioned mount manifest plus local handle/permission state.
- Source bytes: user-selected directories, removable volumes, Git worktrees or approved artifact stores.
- Runtime state: existing SQLite/file-backed services; IndexedDB for browser-only mount handles.
- Full-text retrieval: reuse existing lexical search and evaluate SQLite FTS5 as the minimal local index.
- Vector/graph indexes: optional derived projections; reuse canonical graph and existing retrieval adapters.
- Evidence: existing EKTA evidence/provenance records, not a new independent authority.

No index is the sole copy of source material. Removing an index must not delete original files.

## 8. Acquisition orchestration

Acquisition is separate from mount discovery:
1. Resolve exact source ID and immutable revision from SOURCE.
2. Inspect code/model/data/documentation licenses separately.
3. Estimate bytes, storage, platform compatibility and dependency closure.
4. Run network, disk-space and destination-permission preflight.
5. Use RAKE or the existing specialized source/model adapter.
6. Download to staging with bounded concurrency, resume and rate limits.
7. Verify SHA-256 and signatures where published.
8. Extract safely and preserve LICENSE/NOTICE/copyright records.
9. Promote to Offline Vault or a verified external store.
10. Update derived indexes and resource availability.

Bulk acquisition uses the existing Compute Atlas profiles and per-run limits. A failed item does not cancel unrelated items. Raw archives, models and datasets do not belong in ordinary Git history.

## 9. Security boundaries

MCP is a connector protocol, not a sandbox. Every tool invocation is separately checked for actor, capability, target, path scope, network scope, quota and approval. The Termux bridge uses dedicated allowlists and approval tickets for mutations. See [SECURITY.md](SECURITY.md).

## 10. Explicit non-goals

No mandatory cloud account, no mandatory model download, no unrestricted shell, no silent network crawling, no unbounded background download, no automatic redistribution of third-party repositories, and no claim that browser APIs can access arbitrary device paths.