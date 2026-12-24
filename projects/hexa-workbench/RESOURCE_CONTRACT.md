# HEXA Mount and Resource Availability Contract

## 1. Ownership boundary

HEXA does not own external source identity, acquisition, license review or immutable asset identity.

- `SOURCE/` owns external source records, revision pins, license/provenance metadata and acquisition state.
- `RAKE` owns governed downloads, resume, SHA-256 content-addressed cache and safe archive extraction.
- `EAIR` owns cross-domain asset identity and relations.
- `Offline Vault` owns local verified byte-tree storage and backup/restore.
- HEXA owns the local mount/location overlay and runtime availability state only.

A mount ID identifies a configured location root, not the content stored under it. A source or asset record remains identified by its canonical owner. The overlay binds that existing record to a mount and relative path; it does not mint a competing source ID.

## 2. Mount manifest

The portable mount contract is `schemas/mount-manifest.schema.json`. Example:

```json
{
  "schema_version": "1.0.0",
  "mounts": [
    {
      "mount_id": "external.reference.library",
      "label": "External reference library",
      "adapter": "LINUX_MOUNT",
      "required": false,
      "permission_mode": "READ_ONLY",
      "locator": {
        "root_alias": "REFERENCE_LIBRARY",
        "volume_label": "REFERENCE-SSD"
      },
      "health_policy": {
        "check_on_start": true,
        "startup_timeout_ms": 1500,
        "check_interval_seconds": 300
      },
      "recovery_policy": "REQUIRE_USER_RECONNECT"
    }
  ]
}
```

The mount manifest stores no secrets, bearer tokens, private keys or credentials. Browser directory handles, Android SAF grants and native permission tokens are local runtime state and must not be committed.

## 3. Supported adapter identities

- `BROWSER_DIRECTORY_HANDLE`: user-selected directory handle, browser permission and IndexedDB persistence where supported.
- `DESKTOP_FILESYSTEM`: native desktop path adapter.
- `ANDROID_SAF`: Android Storage Access Framework URI/grant.
- `TERMUX_PATH`: explicitly allowlisted Termux path through the local bridge.
- `LINUX_MOUNT`: mount path plus volume identity/label where available.
- `NETWORK_SHARE`: explicit authenticated share adapter.
- `GIT_WORKTREE`: local checkout bound to repository and immutable revision metadata.

A manifest entry does not grant access. The runtime must independently authorize the requested operation and enforce its scope.

## 4. Availability states

`NOT_CONFIGURED`, `CHECKING`, `AVAILABLE`, `MISSING`, `OFFLINE`, `PERMISSION_REQUIRED`, `INTEGRITY_FAILED`, `INCOMPATIBLE`, `STALE`, `QUARANTINED`, `UNSUPPORTED`.

## 5. Startup and fault isolation

1. Load the HTML shell and local configuration immediately.
2. Load the last known mount-health snapshot.
3. Render the UI without waiting for any external drive, file, model, repository or provider.
4. Check configured mounts asynchronously with strict per-mount timeouts.
5. Update the global status indicator and per-mount state.
6. Resolve workflow dependencies and enable only capabilities whose prerequisites are available.
7. Continue independent work when one mount or resource is missing.

An optional resource never becomes a startup prerequisite. A required resource blocks only the workflow steps that declare it required.

## 6. Workflow dependency semantics

Every task declares:
- `required_resources[]`: block only this task if unavailable;
- `optional_resources[]`: continue with reduced context/capability;
- `fallback_policy`: `NONE`, `APPROVED_LOCATION`, or `APPROVED_PROVIDER`;
- `minimum_integrity`: revision/hash/signature requirements;
- `degradation_policy`: whether reduced-quality execution is allowed.

The planner computes the impacted dependency subgraph. The workflow may end as `PARTIAL` if independent nodes completed.

## 7. Health event record

Every check emits:
- event ID, timestamp and runtime/node ID;
- mount ID and, when applicable, canonical source/asset ID;
- previous/new state;
- check method, bounded duration and permission result;
- observed volume identity, size, digest and revision where applicable;
- error class, remediation code and evidence reference.

Do not store raw file contents, secrets or sensitive absolute paths in health events.

## 8. UI status policy

| Global state | Trigger | Required UI behavior |
|---|---|---|
| Normal | No active required-resource faults | Neutral/green status |
| Degraded | Optional mount missing/offline/stale | Amber theme, persistent banner, count and affected items |
| Action required | Enabled task has unavailable required dependency or missing permission | Orange theme, exact task and reconnect action |
| Integrity incident | Hash/signature mismatch | Red theme, quarantine state and blocked dependent execution |

Color is never the only signal. Display text, icon, affected resource, last-check timestamp and remediation action. An acknowledgement does not clear an unresolved alert. Clear only after a successful recheck or documented waiver.

## 9. Remediation codes

`SELECT_LOCATION`, `CONNECT_VOLUME`, `GRANT_PERMISSION`, `RETRY_CHECK`, `VERIFY_DIGEST`, `UPDATE_REVISION`, `REVIEW_LICENSE`, `INSTALL_ADAPTER`, `CHOOSE_APPROVED_FALLBACK`.