# ESNR Security Model

## Assets
Private tunnel keys, provider credentials, endpoint inventory, DNS configuration, device identity, and connection metadata.

## Threats and controls
| Threat | Required control |
|---|---|
| Private key committed to Git | Placeholder-only examples; secret scanning; CI rejection |
| Malicious or substituted endpoint config | Authenticated source, signature verification, endpoint public-key pinning |
| Traffic escapes during tunnel failure | User-controlled Android lockdown / fail-closed mode |
| DNS leaks | Explicit DNS routing policy and leak tests for IPv4/IPv6 |
| IPv6 bypass | Route IPv6 through tunnel or explicitly block it; never leave behavior implicit |
| Stale or compromised dependency | Pinned versions, provenance, vulnerability and license review |
| Sensitive diagnostic leakage | Redaction, local retention limits, opt-in export |
| Unauthorized control | Android OS VPN consent; no hidden activation |

## Key management
- Generate private keys on the device or through a trusted provider workflow.
- Store key material using Android Keystore-backed protection where compatible with the selected backend.
- Never put private keys, preshared keys, tokens, or complete live tunnel profiles in GitHub Issues, commits, CI logs, or analytics.
- Rotation and revocation must be supported by the provider-side operational procedure.

## Privacy baseline
No browsing history, packet payload, destination URL, or DNS query content is collected. Diagnostics are opt-in and limited to operational metadata. Any remote telemetry requires a separate privacy decision and explicit opt-in.

## Operational safety
Fail-closed mode can intentionally block connectivity when the tunnel is unavailable. The UI must explain this before enabling it and provide a clear, user-authorized recovery path through Android system settings. Never silently weaken the policy.
