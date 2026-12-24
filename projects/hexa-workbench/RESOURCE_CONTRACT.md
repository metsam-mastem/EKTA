# HEXA Resource Contract

## 1. Identity and location

`resource_id` is stable and path-independent. A resource may declare multiple locations. Location resolution must never mutate the canonical resource ID. Paths are platform-specific and must not be copied between unrelated operating systems as if they were portable.

## 2. Manifest example

```json
{
  "schema_version": "1.0.0",
  "resources": [
    {
      "resource_id": "knowledge.cad.handbook",
      "kind": "FILE",
      "required": false,
      "locations": [
        {
          "location_id": "cad-library-usb",
          "adapter": "NATIVE_DIRECTORY",
          "root_alias": "CAD_LIBRARY",
          "relative_path": "handbooks/cad-reference.pdf",
          "priority": 10
        }
      ],
      "integrity": {
        "algorithm": "sha256",
        "expected_digest": null
      },
      "availability_policy": {
        "check_on_start": true,
        "check_interval_seconds": 300,
        "startup_timeout_ms": 1500
      },
      "license": {
        "status": "UNREVIEWED",
        "redistribution_allowed": false
      }
    }
  ]
}
```

## 3. Required fields

- Stable resource and location identifiers.
- Resource kind and optional/required flag.
- Adapter type and location descriptor.
- Integrity policy.
- License/provenance record for acquired external content.
- Availability check policy and resource size limits where applicable.

Secrets, bearer tokens and private keys are forbidden in manifests.

## 4. State transitions

```mermaid
stateDiagram-v2
  [*] --> NOT_CONFIGURED
  NOT_CONFIGURED --> CHECKING
  CHECKING --> AVAILABLE
  CHECKING --> MISSING
  CHECKING --> OFFLINE
  CHECKING --> PERMISSION_REQUIRED
  CHECKING --> INTEGRITY_FAILED
  CHECKING --> INCOMPATIBLE
  MISSING --> CHECKING
  OFFLINE --> CHECKING
  PERMISSION_REQUIRED --> CHECKING
  INTEGRITY_FAILED --> QUARANTINED
  AVAILABLE --> STALE
  AVAILABLE --> OFFLINE
  STALE --> CHECKING
```

## 5. Event record

Every check emits a record with:
- event ID, timestamp, runtime/node ID;
- resource ID and location ID;
- previous and new state;
- check method and bounded duration;
- observed size, digest and revision where applicable;
- error class and remediation code;
- evidence reference.

Do not store raw file contents or secrets in health events.

## 6. Missing-resource policy

- Optional and unused: show in inventory, no blocking banner.
- Optional but referenced by active task: mark task degraded; allow independent steps.
- Required by active task: block dependent step only; show exact resource and action.
- Integrity failure: quarantine and block all consumers of that resource until revalidated.
- Permission required: show reconnect/authorize action; never attempt privilege escalation.

## 7. User-facing remediation codes

`SELECT_LOCATION`, `CONNECT_VOLUME`, `GRANT_PERMISSION`, `RETRY_CHECK`, `VERIFY_DIGEST`, `UPDATE_REVISION`, `REVIEW_LICENSE`, `INSTALL_ADAPTER`, `CHOOSE_APPROVED_FALLBACK`.