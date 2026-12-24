# HEXA System Architecture

## 1. Logical decomposition

```mermaid
flowchart TB
  UI[HTML / PWA Workbench]
  API[Local Control API]
  REG[Resource Registry]
  HEALTH[Resource Health Monitor]
  CONTEXT[Context Compiler]
  POLICY[Capability and Permission Policy]
  DAG[Workflow DAG Compiler]
  BROKER[Execution Broker]
  ADAPTERS[Browser / Desktop / Android / Linux / Remote Adapters]
  WORKERS[Deterministic Workers]
  MODELS[Optional Model Gateway]
  VAULT[Source Vault]
  INDEX[Rebuildable FTS / Vector / Graph Indexes]
  EVIDENCE[Evidence and Audit Store]
  UI --> API
  API --> REG
  REG --> HEALTH
  API --> CONTEXT
  CONTEXT --> DAG
  DAG --> POLICY
  POLICY --> BROKER
  BROKER --> ADAPTERS
  ADAPTERS --> WORKERS
  BROKER -. on-demand only .-> MODELS
  REG --> VAULT
  VAULT --> INDEX
  WORKERS --> EVIDENCE
  HEALTH --> EVIDENCE
```

## 2. Startup sequence — non-blocking

1. Load application shell and local configuration.
2. Load resource manifest and last known health snapshot.
3. Render the interface immediately.
4. Start bounded asynchronous checks for configured resource roots.
5. Update resource health states and the global degradation indicator.
6. Enable capabilities whose prerequisites are available.
7. Keep unrelated capabilities operational when a resource check fails.

A timeout, disconnected disk, denied permission or malformed optional manifest must not crash the shell. Invalid manifest records are isolated and reported; valid records remain usable.

## 3. Resource model

A resource has a stable ID independent of its path. Locations are adapters, not identities. One resource may have several locations (internal disk, removable disk, network share, remote URI). The resolver applies explicit priority and trust policy. A path change does not create a new logical resource.

Resource classes:
- `FILE`, `DIRECTORY`, `REPOSITORY`, `ARCHIVE`, `DATASET`, `MODEL`, `PACKAGE`, `SERVICE`, `DEVICE`, `NETWORK_SHARE`.

Location adapters:
- browser-granted directory/file handle;
- desktop filesystem path;
- Android Storage Access Framework / scoped Termux path;
- Linux mount path;
- Git remote + pinned revision;
- HTTP(S) source with declared fetch policy;
- explicitly configured network share.

The browser cannot freely inspect arbitrary disk paths. It requires user-granted handles and browser support. Desktop/Android/Linux adapters provide native access only after installation and permission grant. Never imply that a static HTML file can bypass these platform boundaries.

## 4. Dependency semantics

Each workflow step declares:
- `required_resources[]`: missing items block this step only;
- `optional_resources[]`: step can run without them, with reduced context/capability;
- `fallback_policy`: `NONE`, `APPROVED_LOCATION`, or `APPROVED_PROVIDER`;
- `minimum_integrity`: hash/signature/revision requirements;
- `degradation_policy`: whether reduced-quality execution is permitted.

The DAG compiler computes a dependency closure. A missing resource must not block unrelated nodes. A blocked node emits a structured reason and remediation action. The overall workflow may finish as `PARTIAL` if independent nodes completed.

## 5. Health monitoring and UI semantics

Global state is derived from resource and workflow impact:
- **Normal:** no active required-resource faults.
- **Degraded:** one or more configured resources are missing/offline/stale, but no current critical workflow is blocked.
- **Action required:** an enabled workflow has a missing required dependency or permission.
- **Integrity incident:** hash/signature mismatch; affected resource is quarantined.

The interface must use more than color: persistent banner, text label, icon, affected-resource count, timestamp, and direct remediation action. Use color tokens consistently:
- normal: neutral/green;
- degraded: amber;
- action required: orange;
- integrity incident: red.

Persist unresolved alerts across restarts. Do not auto-dismiss them when a notification is acknowledged; clear only after a successful recheck or an explicit documented waiver.

## 6. Storage and indexing

- Canonical metadata: versioned JSON/YAML manifests in Git or user-selected config storage.
- Source bytes: user-selected directories, removable volumes, repositories or approved remote stores.
- Runtime state: SQLite on native runtimes; IndexedDB for browser-only mode.
- Full-text search: SQLite FTS5 or browser-local index initially.
- Vector/graph indexes: optional projections, rebuilt from source records.
- Evidence: append-only event records with timestamp, resource ID, location ID, check result, digest and runtime identity.

No index is the sole copy of source material. Removing an index must not delete original files.

## 7. Runtime topology

- Browser/PWA: user interface, manifest editor, local browser storage, user-granted file handles and lightweight checks.
- Desktop runtime: filesystem, Git, process execution, local engines and bounded worker pools.
- Android runtime: browser shell plus optional Termux bridge; no root assumption.
- Linux runtime: filesystem, process, containers and local engines within declared policy.
- Remote nodes: opt-in workers with authenticated transport, task lease, resource limits and evidence return.

A platform adapter must advertise capabilities. Unsupported operations return `UNSUPPORTED`, not a generic failure.

## 8. Download and acquisition orchestration

Acquisition is a separate workflow from resource discovery:
1. Resolve exact source and immutable revision.
2. Inspect license and redistribution terms.
3. Estimate bytes, storage, platform compatibility and required dependencies.
4. Run preflight (network, disk space, destination permissions).
5. Download to a staging directory with resumable chunks where supported.
6. Verify size and SHA-256; verify signatures where published.
7. Extract with path traversal, symlink and decompression-bomb protections.
8. Write provenance and acquisition evidence.
9. Atomically promote into the configured vault.
10. Update derived indexes.

Bulk acquisition runs in bounded batches with concurrency, rate limits, retries, checkpoints and pause/resume. A failed item does not cancel unrelated items. Existing EKTA acquisition workflows and RAKE registry should be reused where applicable.

## 9. Security boundaries

MCP is a connector protocol, not a sandbox. Every tool invocation is separately checked for actor, capability, target, path scope, network scope, quota and approval. See [SECURITY.md](SECURITY.md).

## 10. Explicit non-goals

No mandatory cloud account, no mandatory model download, no unrestricted shell, no silent network crawling, no unbounded background download, no automatic redistribution of third-party repositories, and no claim that browser APIs can access arbitrary device paths.