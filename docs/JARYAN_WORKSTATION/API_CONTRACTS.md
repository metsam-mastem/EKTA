# JARYAN Workstation — API Contracts

**Document ID:** EKTA-API-JW-0001  
**API prefix:** `/api/v1/workstation`  
**Contract version:** 1.0.0

## Transport

- HTTP JSON over loopback for local deployment.
- Default bind: `127.0.0.1`; no wildcard binding.
- UTF-8; timestamps use RFC 3339 UTC.
- No cookies, browser credentials or CORS trust is assumed.
- Network/LAN exposure requires a separate authenticated gateway and threat review.

## Endpoints

### GET `/health`

Returns service readiness and contract version. Does not disclose environment secrets.

Response:
```json
{
  "service": "jaryan-workstation",
  "status": "ok",
  "version": "0.1.0",
  "execution_enabled": false
}
```

### GET `/capabilities`

Returns capabilities implemented by this service and their execution state.

Response:
```json
{
  "runtime_mode": "local-first",
  "policy": "deny-by-default",
  "capabilities": [
    {"id": "WORKSTATION_HEALTH_READ", "state": "available"},
    {"id": "ACTION_PLAN_PREVIEW", "state": "available"},
    {"id": "HOST_COMMAND_EXECUTION", "state": "disabled"},
    {"id": "DEVICE_MUTATION", "state": "prohibited"}
  ]
}
```

### POST `/actions/plan`

Accepts a typed action intent and returns a policy preview. It never executes the action.

Request:
```json
{
  "request_id": "req-001",
  "action": "inspect_workspace",
  "target": "workspace:active",
  "reason": "inventory project files"
}
```

Response:
```json
{
  "request_id": "req-001",
  "decision": "DENY",
  "execution_started": false,
  "reasons": ["authorization_broker_unavailable", "execution_disabled"]
}
```

Caller-supplied `grants`, `approved`, `approval_token`, `shell`, `command` and unknown properties are rejected. The endpoint currently denies all actions because V0.1 has no trusted grant issuer or execution broker.

## Error model

| HTTP | Meaning |
|---|---|
| 200 | Read or plan preview completed |
| 400 | Invalid or forbidden request fields |
| 404 | Unknown route |
| — | Validation errors are normalized to HTTP 400 by the V0.1 API handler |
| 500 | Unexpected internal error; response must not expose secrets |

## Versioning

- Additive optional fields may be introduced within a minor contract release.
- Removing/renaming fields or changing authorization semantics requires a new major contract version.
- API version in path and `contract_version` in capability payload must be updated together.
- Android, Web, Linux and OS targets must declare supported contract ranges.

## Security invariants

1. Request data cannot grant authority.
2. Planning is not execution.
3. A successful HTTP response is not proof of action execution.
4. No endpoint in V0.1 accepts raw shell strings or filesystem paths.
5. The local service must bind to loopback by default.
