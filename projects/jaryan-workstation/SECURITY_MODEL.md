# Security Model

**Document ID:** JWSTN-SEC-0001 · **Version:** 0.2.0 · **Status:** MVP baseline; threat review pending

## Assets
User workspaces, source code, model prompts/outputs, credentials, device permissions, runtime integrity, artifacts and audit/evidence records.

## Trust boundaries
Browser UI ↔ local API; API ↔ workspace filesystem; control plane ↔ adapters; agent/model ↔ tools/external content; Android app ↔ permission system; local host ↔ optional remote services; Workstation ↔ OS build environment.

## Threats and controls

| Threat | MVP control | Future control |
|---|---|---|
| LAN exposure | Explicit loopback bind; reject non-loopback | Authenticated remote mode/firewall |
| Host abuse | Host header allowlist | Authenticated local session |
| Cross-origin mutation | Origin must match Host; no CORS | Per-session CSRF token |
| Path traversal | Strict slug; reject separators and '..'; resolved-root check | Symlink/race-safe filesystem APIs |
| Oversized payload | 8 KiB limit | Quotas/rate limits |
| Malicious plugin | No plugin execution | Signed manifests and isolated adapters |
| Prompt injection | No agent execution | Treat external/tool content as untrusted |
| Secret leakage | No secret API in MVP; audit omits process output | OS-backed secret storage/redaction tests |
| Arbitrary commands | Only fixed python.version diagnostic; no caller argv/executable/shell | Signed capability manifests and approvals |
| Process abuse | 3-second timeout; 4096-character output caps; fixed cwd and minimal environment | OS-level CPU/memory/process quotas |
| Container escape | No container runtime | Rootless OCI and host isolation validation |
| Privilege escalation | No root/privilege bridge | Scoped grants; no implicit elevation |
| Device damage | No device-control operation | Separate approval, interlocks and recovery |
| Data loss | No delete API; data outside source tree | Backup/restore drills and integrity checks |

## Authority levels
L0 Observe: read approved status/metadata. L1 Workspace: write only inside authorized workspace. L2 Runtime: execute approved adapters under policy/resource limits. L3 Device/system: privileged device, boot, partition, firmware or system operations; disabled by default and requires explicit per-operation approval and independent recovery validation.

## Security invariants
Default deny; discovery is not permission; no ambient shell/filesystem/network/credential access; workspace scope mandatory for workspace operations; policy before side effects; human approval for destructive/external/financial/publication/deployment/device/safety operations; audit invocation identity/capability/scope/policy/runtime/limits/outcome; secrets never enter Git/logs/exports; unsupported isolation blocks execution.

## MVP residual risks
No authentication. Single-user local development only. Other local processes can connect to loopback. Do not expose via LAN, tunnel, reverse proxy or public interface. Python standard-library HTTP server is not production-grade. Process allowlist contains only a harmless version diagnostic; it is not a general sandbox. OS-level process quotas are not enforced. Threat-model review and authenticated local sessions remain open.
