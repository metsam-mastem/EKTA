# JBR — Security and Permission Model

**Default posture:** deny by default; read-only integrations; no privileged Android bridge in 0.1.

| Capability | 0.1 behavior | Future gate |
|---|---|---|
| External navigation | HTTP/HTTPS only, opened by host browser | Domain policy and safe-browsing integration |
| GitHub public read | Public REST read only | OAuth/device flow, token vault and scoped permissions |
| Git writes | Disabled | Explicit user approval, branch protection and audit |
| Model API | Direct user-configured endpoint | Secret vault, origin allowlist, provider policy |
| MCP | Registry and plan preview only | Authenticated transport, per-tool grants and approvals |
| Shell / filesystem | Not exposed | Native bridge threat model and sandbox |
| Device control | Disabled | Explicit capability, hardware lock and audit |
| Offline cache | Static JBR shell only | Content provenance, quota and invalidation policy |

Do not place tokens, API keys, passwords, private repository content, or personal data in Git. Never trust a plugin manifest or model output as an authorization decision.
