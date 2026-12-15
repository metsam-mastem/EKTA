# 05 — Agentic Systems and Orchestration

## Definition
An agentic system combines instructions, one or more models, bounded tools, state, a control loop and guardrails to pursue a task. A chatbot that only generates answers is not automatically an agent. Agentic does not mean autonomous, authorized or safe.

## Components
Agent specification; model adapter; planner; state store; tool registry; policy engine; execution broker; evaluator; evidence ledger; human approval/override.

## Bounded lifecycle
```mermaid
stateDiagram-v2
 [*] --> Intake
 Intake --> Plan
 Plan --> Authorize
 Authorize --> Execute: grant
 Authorize --> Blocked: denied
 Execute --> Observe
 Observe --> Evaluate
 Evaluate --> Complete: criteria met
 Evaluate --> Plan: more work
 Evaluate --> Failed: unrecoverable
 Complete --> [*]
 Blocked --> [*]
 Failed --> [*]
```
Set maximum steps, deadline, token/cost budget, tool-call budget, cancellation and terminal-state policy.

## Multi-agent patterns
| Pattern | Description | Risk |
|---|---|---|
| Supervisor/worker | Supervisor delegates to specialists | Bottleneck, supervisor error |
| Pipeline | Sequential specialist handoff | Error propagation |
| Parallel fan-out/fan-in | Concurrent independent tasks | Write races, duplication |
| Critique/debate | Independent candidates challenge outputs | Correlated errors, cost |
| Shared blackboard | Agents write structured shared state | Race and provenance loss |
| Hierarchical teams | Coordinators delegate to subteams | Coordination complexity |

Prefer one agent plus tools until measurable gains justify multi-agent operation.

## Tool contract
Declare stable name/version, input/output JSON Schema, side-effect class, required capability/resource scope, timeout/retry/idempotency, data classification, network access, audit fields, errors and quotas. Model-generated tool requests are untrusted; validate and authorize outside the model.

## Protocol boundaries
Function calling is a model-to-application invocation contract. MCP connects AI applications to tools/resources/prompts. A2A supports agent-to-agent task interoperability. REST/gRPC/events remain general integration interfaces. Protocol compatibility does not grant trust or permissions.

## Human approval
Require explicit approval for irreversible or externally visible actions: payment, purchase, deletion, publication, deployment, merge, credential changes, sensitive data export and physical actuation. Scope approvals by target, operation, expiry and limits.

## EKTA integration
Reuse `docs/AGENT_ECOSYSTEM/`, `orchestration/agents.yml`, `orchestration/plugins.yml`, `runtime/ekta_runtime/agent_factory.py` and `runtime/ekta_runtime/plugin_orchestrator.py`. Plan-only foundations must not be described as autonomous execution.
