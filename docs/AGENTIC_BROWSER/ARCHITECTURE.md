# ABE — System Architecture

## Layer model

```text
Human Operator / External Agent
          |
          v
Agent Interface & Task Contract
          |
          v
Agentic Control Plane
  Planner | Policy Broker | Approval Gate | Scheduler
          |
          v
Browser Capability API
  Navigate | Observe | Search | Extract | Interact
  Transfer | Mutate | Execute (restricted)
          |
          v
Browser Adapter
  Playwright / WebDriver BiDi / CDP (trusted service only)
          |
          v
Isolated Browser Runtime
  Chromium first; other engines behind adapters
          |
          v
Web Applications | APIs | Documents | Public Resources
```

## Control plane and data plane

**Control plane:** identity, session allocation, task state, capability grants, approval, budgets, scheduling, audit and cancellation.

**Data plane:** navigation, document loading, DOM/accessibility observation, screenshots, network events, downloads and browser input.

The control plane authorizes typed operations. The data plane performs them. A raw browser debugging endpoint must never become the agent-facing authorization interface.

## Browser interaction modes

| Mode | Mechanism | Use |
|---|---|---|
| Semantic | Accessibility tree, roles, labels and stable references | Preferred for normal interaction |
| DOM | Structured document inspection and locators | Extraction and deterministic automation |
| Visual | Screenshot and coordinate interaction | Canvas, remote desktop and inaccessible controls |
| Protocol | CDP or WebDriver BiDi | Trusted adapter implementation only |
| Site-native | WebMCP or declared site tools | Structured application operations, after schema and origin validation |

Prefer semantic/DOM operations. Escalate to visual interaction only when structural observation is insufficient. Keep protocol-level authority inside the trusted adapter.

## Session model

A browser session is an isolated execution context with:
- immutable session ID and owner actor;
- browser engine and pinned version;
- profile mode: ephemeral, isolated-persistent or explicitly delegated;
- allowed origins and network policy;
- granted capabilities and expiry;
- resource/time budgets;
- task correlation and audit sequence;
- artifact and evidence references;
- explicit lifecycle state: CREATED, ACTIVE, PAUSED, CLOSING, CLOSED, FAILED.

A session must not silently inherit cookies or storage from a human's default profile.

## Capability classes

| Capability | Examples | Default |
|---|---|---|
| OBSERVE | snapshot, screenshot, read visible text | Allow only with grant |
| NAVIGATE | open URL, follow approved link | Allow only with grant and origin policy |
| INTERACT | click, type, select, scroll | Grant; approval depends on target/action |
| TRANSFER | upload, download, export | Approval and bounded path/size policy |
| MUTATE | submit, edit, delete, purchase, send | Explicit approval required |
| EXECUTE | evaluate JavaScript, invoke shell or arbitrary code | Disabled by default; separate sandbox and approval required |

## Threat model

| Threat | Control |
|---|---|
| Prompt injection in page content | Treat all page content as untrusted; instruction/data separation |
| Cross-origin credential leakage | Origin allowlist, isolated profiles, secret redaction |
| Confused deputy | Actor-bound grants and target-bound authorization |
| Unsafe downloads/uploads | MIME, size, path and malware checks; explicit destination |
| Destructive form submission | Mutation classification and human approval |
| Browser escape / host access | No direct raw CDP, shell or filesystem exposed to model |
| Session cross-talk | Per-task context/profile isolation |
| Runaway agent | Step, time, token, network and cost budgets; cancellation |
| Tool/schema spoofing | Validate adapter identity, schema, version and provenance |
| Audit gaps | Append-only action and approval events |

## Integration contracts

ABE exports a narrow typed browser capability contract to Plugin Orchestration. MCP is an adapter transport, not the policy authority. JBR consumes the same contract through a local API when integration is implemented. UCM stores approved durable context; Evidence stores immutable source/action evidence. Neither is duplicated inside ABE.

## Technology selection

- Initial browser adapter: Playwright, because it provides cross-engine automation and an existing MCP ecosystem.
- Chromium-specific diagnostics: CDP, restricted to the adapter.
- Standards-oriented cross-browser event interface: WebDriver BiDi where supported.
- Semantic action assistance: optional Stagehand or Browser Use adapter; neither owns permissions.
- Agent transport: MCP adapter with typed schemas; direct internal API remains canonical.
- Persistence: reuse EKTA Runtime and its existing persistence owners; do not add a competing general database.
