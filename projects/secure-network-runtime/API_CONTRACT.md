# ESNR API and State Contract

**Contract version:** 0.1.0

## 1. Control interface

The initial Android implementation uses an in-process typed interface. A local HTTP API is not required for the MVP.

| Operation | Input | Result |
|---|---|---|
| `connect()` | optional endpoint ID | accepted state transition; OS permission may be required |
| `disconnect()` | none | user intent recorded; tunnel teardown requested |
| `getStatus()` | none | current state and redacted health snapshot |
| `listEndpoints()` | none | configured endpoints with non-secret metadata |
| `selectEndpoint(id)` | endpoint ID | selected endpoint or validation error |
| `runDiagnostics()` | none | reachability, handshake age, DNS and route checks |

## 2. Status object

```json
{
  "schema_version": "1.0",
  "state": "CONNECTED",
  "user_intent": "CONNECTED",
  "endpoint_id": "eu-primary",
  "transport": "wireguard",
  "last_handshake_at": "2026-12-11T00:00:00Z",
  "latency_ms": 42,
  "tunnel_reachable": true,
  "dns_healthy": true,
  "fail_closed": false,
  "last_error_code": null
}
```

All timestamps are UTC ISO-8601. The example is illustrative, not live telemetry.

## 3. Error codes
- `VPN_PERMISSION_REQUIRED`
- `CONFIG_INVALID`
- `CREDENTIAL_MISSING`
- `ENDPOINT_UNREACHABLE`
- `HANDSHAKE_TIMEOUT`
- `DNS_FAILURE`
- `ROUTE_VALIDATION_FAILED`
- `RETRY_BUDGET_EXHAUSTED`
- `ANDROID_SERVICE_RESTRICTED`

Errors must be actionable and must not expose keys, tokens, private addresses, or raw provider configuration.

## 4. Configuration contract
Endpoint entries require a stable ID, display label, tunnel type, endpoint address, public key (WireGuard), allowed IP ranges, DNS policy, and a reference to locally stored private-key material. Private key bytes and credentials are forbidden in tracked YAML/JSON files.

## 5. Compatibility
Unknown fields are ignored only when explicitly marked as extension fields. Breaking changes require a schema version increment and migration tests.
