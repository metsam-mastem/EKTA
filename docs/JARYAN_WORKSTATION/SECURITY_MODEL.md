# JARYAN Workstation — Security Model

**Document ID:** EKTA-SEC-JW-0001  
**Version:** 0.1.0  
**Policy:** DENY BY DEFAULT

## 1. Assets

- Device integrity and boot chain.
- User files, source repositories and workspace metadata.
- Model prompts, context and generated artifacts.
- API tokens, signing keys and provider credentials.
- Local processes, network interfaces and attached hardware.
- Approval records, audit events and build provenance.

## 2. Trust zones

| Zone | Examples | Trust |
|---|---|---|
| Z0 | Human operator and device owner | Authority source, still requires explicit action |
| Z1 | Signed application and local control plane | Trusted only after integrity checks |
| Z2 | Model output, repository content, downloaded templates | Untrusted data |
| Z3 | Third-party adapters, plugins, packages | Untrusted until reviewed and isolated |
| Z4 | Remote workers and cloud providers | Separate trust domain |
| Z5 | Bootloader, partitions, firmware, physical interfaces | Critical impact zone |

## 3. Threat model

| Threat | Control |
|---|---|
| Prompt injection in repository/docs | Treat content as data; never as policy or authorization |
| Agent privilege escalation | No ambient root; capability-scoped broker |
| Arbitrary command execution | No raw shell API; fixed executable + argv allowlist in future broker |
| Path traversal / symlink escape | Canonical path resolution, root confinement, symlink rejection |
| Malicious plugin/dependency | Provenance, pinning, review, isolated adapter process |
| Secret exfiltration | Secret separation, environment allowlist, output redaction |
| LAN exposure / CSRF | Loopback default; authenticated gateway required for network exposure |
| Resource exhaustion | CPU/RAM/disk/time/process quotas and cancellation |
| Supply-chain compromise | Lockfiles, SBOM, checksums, signatures and provenance |
| Device bricking | Destructive device operations prohibited in current scope |
| Unauthorized approval | Trusted grant issuer, target/action binding, expiry and nonce (future) |

## 4. Capability levels

| Level | Capability | Policy |
|---|---|---|
| C0 | Read health, capability and metadata | Allowed |
| C1 | Read scoped workspace files | Future; explicit workspace boundary |
| C2 | Write inside disposable workspace | Future; diff preview and approval |
| C3 | Install dependencies, run build/test process | Future; allowlist, limits and approval |
| C4 | Container, network or remote-worker execution | Future; isolated backend and separate grants |
| C5 | Root, boot, partition, firmware or physical-device mutation | Prohibited in this project scope |

## 5. Approval protocol (target)

An authorization grant must bind:
- authenticated principal and approving human;
- exact device/workspace identity;
- action and capability;
- immutable input digest;
- allowed resource envelope;
- issue/expiry time and one-time nonce;
- policy version and audit correlation ID.

A model cannot create, extend or self-approve a grant. A grant cannot be reused for a different action, target or input digest.

## 6. Audit events

Minimum fields: event ID, timestamp, actor, principal type, device ID, action ID, target ID, capability, policy version, input digest, approval reference, adapter/version, decision, result, evidence references.

Secrets and raw credential values must never be logged.

## 7. V0.1 enforced controls

- API exposes only health, capabilities and plan preview.
- Loopback binding is the default.
- Action request rejects extra fields.
- Caller cannot provide grants or approval claims.
- All plan requests are denied.
- No process execution, device mutation, root, package installation, network worker or container endpoint exists.

## 8. Security release gates

No execution capability may be enabled until threat review, authorization broker, isolation backend, audit persistence, cancellation, resource limits, path confinement, secret redaction, dependency pinning and adversarial tests are implemented and evidenced.
