# EKTA Offline / Online / Hybrid Security Model

## 1. Security objectives

Protect canonical knowledge integrity, user data confidentiality, execution targets, provider credentials, engineering artifacts and physical devices. Apply least privilege and fail-closed behavior.

## 2. Trust zones

| Zone | Examples | Default trust |
|---|---|---|
| Canonical repository | Git-tracked source and schemas | Governed source; changes still require review |
| Local derived state | SQLite, FTS, vectors, cache | Rebuildable; local-only |
| User staging | Imports, drafts, restore previews | Untrusted until validated |
| Local provider | Ollama, llama.cpp, local CLI | Not trusted merely because local |
| Remote provider | Cloud AI, web APIs | External processor; data egress controlled |
| Plugin/adapter | Third-party code and binaries | Untrusted until reviewed and isolated |
| Remote worker | Workstation/VPS/compute host | Separate execution principal |
| Physical target | MCU, board, robot, instrument | High-impact; explicit target authorization |

## 3. Threat controls

- Deny-by-default capability grants.
- Separate discovery/inspection from execution.
- Pin adapter versions and verify checksums/signatures where available.
- Use process/container/VM isolation appropriate to risk.
- Apply filesystem allowlists and path traversal protections.
- Bound CPU, RAM, disk, network, runtime and output size.
- Require explicit approvals for EDIT, FLASH, DEVICE_CONTROL and PUBLISH.
- Serialize shared-file writes and hardware operations.
- Keep immutable audit records for approvals, denials, starts, outputs and failures.
- Treat retrieved web pages, model output and tool output as untrusted data.
- Never execute instructions embedded in retrieved content.
- Keep API keys in OS credential stores or secret managers; never in Git, logs or browser localStorage.
- Redact secrets and personal data from telemetry and evidence.

## 4. Data egress classification

Every task must declare one of:
- `PUBLIC`: safe for public services.
- `INTERNAL`: only approved organizational services.
- `CONFIDENTIAL`: local or explicitly approved processor only.
- `RESTRICTED`: local-only unless a separately approved legal/security basis exists.

Classification names are proposed defaults; project governance may define stricter rules. Unknown classification must not be treated as PUBLIC.

## 5. Network exposure

The current Runtime is documented as loopback-bound and unauthenticated. It is not production-ready for LAN, multi-user or public deployment.

Before exposing any endpoint:
- authenticate users and services;
- authorize each operation and object;
- use TLS and a reviewed reverse-proxy policy;
- implement CSRF defenses for cookie-based sessions;
- add rate and request-body limits;
- validate CORS allowlists;
- add audit events and retention controls;
- review secrets, logs and backup encryption;
- complete a threat model and penetration/security test.

## 6. AI-specific controls

- Provider choice follows data classification.
- Prompt context includes only task-relevant data.
- Retrieved content is quoted/cited as evidence, not treated as executable instruction.
- Model output is a proposal until validated.
- Tool calls require policy authorization independent of model intent.
- Local inference is not automatically safe; local tools can still damage data or hardware.
- Cloud fallback must be explicit and must not transmit restricted inputs silently.

## 7. Physical engineering controls

Flashing firmware, energizing circuits, GPIO actuation, calibration and robot motion are high-impact actions. Require target identity, electrical/mechanical safety checks, bounded parameters, operator approval, emergency stop/rollback plan and recorded measurement evidence. No general-purpose agent may autonomously energize hardware.

## 8. Incident and recovery

Record incident ID, affected node/provider, time range, scope, data exposure, action taken, evidence hashes and recovery steps. Rotate compromised credentials, revoke worker leases, isolate affected nodes, preserve logs and validate restored state before returning to service.
