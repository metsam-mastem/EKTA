# EKTA Agent Factory & Runtime

**Component ID:** EKTA-AFR  
**Version:** 0.1.0  
**Maturity:** IMPLEMENTED — descriptor generation and plan-only routing slice  
**Execution status:** NOT ENABLED

## Scope

AFR provides a governed entry point for defining agent profiles and generating typed starter descriptors for agents, bots, scripts and workflows. It validates agent profiles against the canonical schema and routes task requests deterministically against the registered profile catalog.

AFR extends the existing Agent Ecosystem and Plugin Orchestration. It does not create a second plugin registry, permission authority, queue, model gateway, tool runtime, knowledge store or execution broker.

## Artifact types

| Type | Generated output | Execution |
|---|---|---|
| Agent | Schema-valid agent profile | Not enabled |
| Bot | Adapter and message-contract descriptor | Not enabled |
| Script | Python starter source plus execution policy | Not enabled |
| Workflow | Workflow descriptor referencing the existing planner | Plan only |

Generated outputs are proposals. They are not automatically written to canonical directories, installed, launched, scheduled or published.

## Runtime API

Python entry points:

- `AgentFactory(root).generate(kind, name, purpose)`
- `AgentRegistry(root).load()`
- `AgentRuntime(root).plan(objective, requested_capabilities, preferred_agent_id=None)`

Supported kinds: `agent`, `bot`, `script`, `workflow`.

## Routing behavior

1. Load and validate `orchestration/agents.yml`.
2. Reject unknown capability names and empty objectives.
3. Filter registered/available profiles by the complete requested capability set.
4. Apply an optional preferred agent ID.
5. Select the lexicographically first matching agent for deterministic results.
6. Return a plan or explicit BLOCKED result.

The planner does not call an LLM, plugin, shell, network, process, filesystem writer or device.

## Security invariants

- Profile declarations do not grant permissions.
- Execution remains disabled.
- Generated script source is inert text and is never imported or executed.
- Bots require an external adapter and external credential broker.
- Workflow authorization remains external and approval-gated.
- Agent/model/tool outputs remain untrusted data.
- No secret is accepted as a generator input or persisted by AFR.

## Acceptance criteria

- Existing profile registry loads and validates.
- All four artifact kinds generate non-executable descriptors.
- Invalid kind, slug, purpose and capability inputs fail closed.
- Task routing is deterministic and capability-constrained.
- No generated artifact is executed or persisted automatically.
- Existing Plugin Orchestration remains the sole workflow planning control plane.

## Deferred capabilities

Model/provider adapters, conversational bot adapters, script sandboxing, persistent job ledger, event journal, approval broker, execution workers, cancellation, telemetry and multi-agent delegation remain NOT IMPLEMENTED. Each requires a separate security review and acceptance tests.
