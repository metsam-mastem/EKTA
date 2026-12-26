# FLUJO Security Assessment and Deployment Controls

## Source-documented trust boundaries

The supplied FLUJO `SECURITY.md` explicitly describes FLUJO as a trusted-owner local agent runtime. It states:

- local MCP servers and installation scripts can run with host-user filesystem, environment and network privileges;
- a trust checkbox, scanner score or MCP App iframe does not sandbox those processes;
- the public default encryption password is compatibility protection, not private credential protection;
- legacy records are not automatically re-encrypted;
- workspace boundaries do not provide multi-user authorization;
- owner login, private encryption profiles and container-isolated MCP profiles are available but off unless enabled;
- FLUJO is not a multi-user system and must not be exposed publicly without owner login.

## EKTA mandatory controls

1. Default bind address: loopback only.
2. Owner authentication: mandatory before any remote access.
3. Private encryption profile: mandatory before importing or storing provider credentials.
4. MCP: only reviewed servers; isolated container profile preferred.
5. Host launches: explicit owner consent, recorded with scope and expiry.
6. Network egress: deny by default for isolated workers; allowlist required.
7. Secrets: external secret manager or OS key store; never plain-text in EKTA repo, flow inputs or logs.
8. Approval: EKTA policy gate for external writes, financial operations, account changes, deletion and publication.
9. Audit: append-only execution intent, approval, runtime run ID, result digest and actor.
10. Backup: encrypted, tested restore; recovery drill before production.

## Threats and mitigations

| Threat | Impact | Control |
|---|---|---|
| Malicious or compromised MCP server | Host compromise / data exfiltration | Review source, isolate process, egress allowlist, least privilege |
| Public unauthenticated endpoint | Unauthorized execution / data disclosure | Loopback default, owner login, network policy |
| Default or weak encryption passphrase | Credential disclosure from data files | Private passphrase profile, migration and restore test |
| Prompt injection via tool/resource content | Unauthorized tool actions | Treat tool output as untrusted; policy gate outside model |
| Duplicate/replayed callbacks | Repeated side effects | Idempotency keys and state-machine validation |
| Cross-workspace data access | Data leakage | Do not treat logical workspaces as security tenants |
| Unbounded automation | Cost, abuse or runaway actions | Quotas, deadlines, circuit breakers, owner-visible stop controls |

## Release gate

Security status remains **BLOCKED** until:
- owner authentication and encryption profiles are enabled and tested;
- MCP execution profile is verified on the target OS;
- no public/network exposure bypass exists;
- independent threat-model review is completed;
- backup/restore and incident-response drills pass;
- EKTA adapter conformance proves approval is enforced before side effects.

This document does not claim that these controls have already been configured in the supplied FLUJO archive.
