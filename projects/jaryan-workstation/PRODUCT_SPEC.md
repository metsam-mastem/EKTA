# Product Specification

**Document ID:** JWSTN-PRD-0001 · **Version:** 0.2.0 · **Status:** BASELINE

## Objective
Provide a portable, local-first workstation with one governed control plane for engineering workspaces, local runtimes, tools, AI models and device-connected workflows. Core workflows must remain usable without cloud accounts.

## Delivery targets

| Target | Role | Initial boundary |
|---|---|---|
| EKTA repository | Canonical specifications, contracts, source and evidence | Foundation implemented |
| Linux Runtime | Local API, workspace manager, execution adapters | Workspace API and fixed read-only diagnostic invocation implemented; general execution deferred |
| Web App | Browser control plane served by local runtime | Workspace MVP implemented |
| Android App | Native shell, permission-aware status and runtime client | Planned; no device APIs yet |
| OS Track | Boot/kernel/userspace/driver research | Parallel R&D; not needed by MVP |

## Primary journeys
1. Start the local runtime and verify readiness.
2. Create and list isolated workspaces.
3. Inspect device/runtime capabilities before enabling adapters.
4. Discover a tool/model and inspect declared permissions.
5. Request an operation, preview effects and receive a policy decision.
6. Execute through a bounded adapter and collect evidence.
7. Pause/revoke an agent or terminate an execution.
8. Export a reproducible project bundle without secrets or host-specific state.

## Functional modules
Workstation Shell; Workspace Manager; Runtime Supervisor; Capability Registry; Policy Engine; Sandbox Manager; Model Gateway; MCP Gateway; Device Bridge; Web Console; Android Shell; OS Engineering Track.

## Non-functional requirements
Local-first; offline-capable after dependency provisioning; low-resource startup; ARM64 compatibility; Persian RTL and English LTR; reproducible builds; project isolation; structured logs; bounded resources; cancellation; portable data; explicit capability grants; no ambient root; no mandatory hosted AI provider.

## MVP non-goals
No unrestricted shell/agent execution; only a fixed read-only Python version diagnostic is permitted in MVP; no real Docker promise on Android, no automatic root, no device flashing, no bootloader unlocking, no partition modification, no custom kernel, no multi-user remote service, no cloud dependency and no production-readiness claim.

## Success measures
Local service starts; workspace API tests pass; UI creates/lists workspaces; default network exposure is loopback-only; data persists outside source tree; no device mutation occurs. Later gates add adapter lifecycle, sandbox evidence, Android packaging, offline model integration and OS compatibility proofs.
