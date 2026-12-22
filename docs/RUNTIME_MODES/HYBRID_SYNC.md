# EKTA Hybrid Runtime — Synchronization and Reconciliation

## 1. Purpose

Hybrid mode combines independently operable local nodes with approved online services. It must preserve local availability without allowing silent data loss or uncontrolled replication.

## 2. Three distinct communication mechanisms

1. **File synchronization:** transfers selected files between devices.
2. **Service connectivity:** allows a client to call an API hosted on another node.
3. **Remote execution:** dispatches a bounded job to a worker and collects evidence.

These mechanisms are not interchangeable. Syncthing transfers files; Tailscale provides private network connectivity; an API/worker protocol performs service calls and remote execution.

## 3. Node topology

Each node has:
- a local EKTA checkout pinned to a Git commit;
- its own local database and indexes;
- a node identity and capability profile;
- a local event/change journal;
- optional local model and tool adapters;
- an explicit sync policy.

A node may be mobile, laptop, workstation, NAS or remote server. Nodes do not share a live SQLite database file.

## 4. Synchronization channels

| Channel | Suitable data | Restrictions |
|---|---|---|
| Git fetch/push | Canonical text, schemas, code and versioned docs | Branch/PR governance; never force-push by default |
| Syncthing | Explicitly selected non-live files and artifacts | Exclude secrets, active DB files, caches and temporary staging |
| API changeset exchange | Drafts, events, job status and structured records | Authenticated schema-validated endpoints |
| Object storage | Large immutable artifacts | Checksums, encryption, retention and access controls |

## 5. Change journal

A changeset should include:
- changeset ID and schema version;
- originating node ID;
- source repository and base commit;
- actor identity and creation time;
- entity/document ID and operation type;
- content hash and immutable payload reference;
- provenance and license metadata;
- dependency/parent changeset IDs;
- conflict policy and review status.

Changesets are append-only until explicitly superseded. Do not silently mutate previously accepted evidence.

## 6. Conflict classes and resolution

| Conflict | Resolution |
|---|---|
| Same canonical file changed on two branches | Git merge/rebase with human review |
| Two drafts for same concept ID | Preserve both; adjudicate ID and semantic collision |
| Taxonomy changed on one node | Validate dependent records against target revision |
| Derived index differs | Rebuild from canonical revision |
| Job status arrives out of order | Use job ID, event sequence and monotonic transition rules |
| Binary artifact hash differs | Preserve both artifacts and inspect provenance |
| Local settings differ | Apply explicit per-node ownership; do not merge blindly |

Last-write-wins is not an acceptable default for canonical knowledge, engineering evidence or security policy.

## 7. Offline queue and idempotency

Each queued operation requires:
- stable operation ID;
- idempotency key;
- expected source revision;
- bounded retry policy;
- expiry/retention;
- cancellation state;
- explicit approval state for sensitive actions.

Only idempotent and safe operations may be automatically retried. Device control, flashing, publishing and physical actuation require fresh authorization and target validation.

## 8. Reconciliation lifecycle

`CAPTURE → VALIDATE → CLASSIFY → COMPARE → RESOLVE → REVIEW → APPLY → VERIFY → RECORD`

Applying a changeset to canonical knowledge remains a governed Git operation. Sync must not write directly into canonical directories.

## 9. Recovery

- Keep Git history and Git-native backups for canonical content.
- Keep separate backups for workspace state and artifacts.
- Record checksums and source revisions.
- Test restore into an isolated directory before replacement.
- Retain conflict copies until adjudication is complete.
- Never claim recoverability without a successful restore test.

## 10. Candidate tools

- **Git:** canonical version control and merge.
- **Syncthing:** optional peer-to-peer file transfer for selected files.
- **Tailscale:** private connectivity between authorized nodes.
- **SSH/SFTP:** explicit administrative and artifact transfer where needed.
- **HTTPS API:** structured changeset and worker protocol.

Tool selection remains subject to license, platform, threat-model and acceptance review.
