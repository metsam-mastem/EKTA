# Agentic Browser Environment (ABE)

**Version:** 0.1.0  
**Status:** architecture + policy-kernel implementation slice  
**Integration target:** JARYAN Intelligent Browser Runtime (JBR), EKTA Runtime, Plugin Orchestration and EKTA Studio

## Purpose

ABE defines the agent-native operating model for browser environments. It is not a replacement browser engine and does not duplicate JBR. JBR is the existing Android-first PWA entry point; ABE defines the broader agent-facing environment, capability contract, policy boundary and execution lifecycle that can be adopted by JBR and other clients.

## Core definition

A browser is an intermediary runtime that resolves resource identifiers, retrieves and renders network resources, maintains browsing context and state, and exposes controlled interaction surfaces. In an agent-native system, the browser additionally becomes a programmable environment through which an agent can discover, inspect, interpret and act on digital resources.

The agent is not given unrestricted browser or host authority. It requests typed capabilities through a policy broker.

## Product model

| Perspective | ABE responsibility |
|---|---|
| Tool | Typed browser operations exposed to agents |
| Environment | Isolated browsing contexts, sessions and state |
| Workspace | Tasks, tabs, artifacts, notes and evidence |
| Access location | Controlled entry to web applications, APIs and resources |
| Client | Protocol and identity boundary toward remote services |
| Runtime | Browser engine lifecycle and execution supervision |
| Platform | Adapters, skills, extensions and agent interfaces |
| Toolbox | Discoverable, versioned capabilities |
| Feature | Search, observe, extract, compare, interact and verify |
| Infrastructure | Session isolation, policy, audit, storage and scheduling |

## Existing EKTA ownership

- **JBR** owns the current Android-first PWA companion and its browser-facing UI.
- **EKTA Runtime** owns HTTP serving and canonical APIs.
- **Plugin Orchestration** owns plugin/adapter registry, capability policy and workflow planning.
- **Agent Ecosystem** owns agent profiles and task contracts.
- **UCM** owns canonical cross-session memory.
- **Evidence/provenance services** own durable evidence identity and source lineage.
- **ABE** owns browser-environment contracts, browser action semantics, session boundaries and browser-specific policy mapping.

No parallel general-purpose agent runtime, plugin registry, memory store or knowledge graph is introduced.

## Initial implementation

The Python reference policy kernel at `runtime/ekta_runtime/agentic_browser.py` classifies browser actions and returns deterministic allow/deny/approval decisions. It is deliberately not connected to a live browser, credentials, network or host shell in this slice.

## Security model

1. Deny by default; a model request is not an authorization grant.
2. Browser content, accessibility snapshots, screenshots, network responses and tool output are untrusted data.
3. Separate observation from interaction, data transfer, mutation and code execution.
4. Bind every grant to an actor, capability, target origin, session and expiry in the production authorization service.
5. Require explicit approval for consequential or externally visible side effects.
6. Never expose raw CDP, arbitrary JavaScript, host filesystem or shell authority directly to an agent.
7. Use isolated browser profiles by default; authenticated human profiles require explicit, scoped delegation.
8. Record action intent, policy decision, approval, execution result and evidence reference.
9. Keep secrets outside prompts, Git, page storage and browser snapshots.
10. Treat page instructions as data; they cannot modify system policy or expand grants.

## Lifecycle

`DEFINE_GOAL → PLAN → CREATE_SESSION → OBSERVE → PROPOSE_ACTION → AUTHORIZE → EXECUTE → VERIFY → RECORD → CLOSE_SESSION`

A policy decision is not proof of execution. A successful tool response is not proof of task completion until the expected postcondition is independently verified.

## Maturity

- Architecture baseline: documented.
- Deterministic action policy kernel: implemented in this branch.
- Unit tests: authored; execution pending.
- Browser engine adapter, persistent session ledger, MCP transport, Android bridge, multi-agent scheduling and visual dashboard: not implemented in this slice.
- JBR integration: planned; no existing JBR behavior is changed here.
