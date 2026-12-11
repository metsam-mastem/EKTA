# EKTA Agent Ecosystem

**Version:** 0.1.0  
**Maturity:** PROPOSED / registry contract foundation  
**Execution status:** NOT ENABLED

## Purpose

Define a governed multi-agent system for EKTA. Agents are specialized, versioned workers that consume typed task envelopes, request bounded capabilities, delegate through the existing workflow planner, and return evidence-linked results.

This subsystem extends the existing Plugin Orchestration control plane. It does not create a second plugin runtime, permission authority, workflow engine, knowledge store, or project governance model.

## Existing foundations reused

- `runtime/ekta_runtime/plugin_orchestrator.py`: deterministic DAG planning and capability checks.
- `orchestration/plugins.yml`: plugin and tool adapter inventory.
- `schemas/plugin-manifest.schema.json`: plugin contract.
- `schemas/plugin-workflow.schema.json`: workflow request contract.
- `/api/v1/plugins` and `/api/v1/plugins/plan`: read-only inventory and plan preview.
- `AGENTS.md`: repository contribution and evidence policy.

## Agent profile registry

The initial registry is `orchestration/agents.yml`; its profile contract is `schemas/agent-profile.schema.json`. Agent task exchange uses `schemas/agent-task.schema.json`.

A profile defines:
- stable agent ID and semantic version;
- specialist role and bounded purpose;
- lifecycle status and autonomy mode;
- declared capabilities and plugin dependencies;
- typed input/output contract references;
- approval gates, step budget and timeout.

A registered profile is descriptive metadata. It is not a running process and does not authorize execution.

## Initial specialist set

| Agent ID | Responsibility |
|---|---|
| `ekta.orchestrator` | Task decomposition and routing |
| `ekta.research` | Source discovery and provenance |
| `ekta.knowledge` | Taxonomy, concepts and graph |
| `ekta.engineering` | Engineering analysis and verification plans |
| `ekta.developer` | Isolated code changes and tests |
| `ekta.reviewer` | Independent technical review |
| `ekta.validation` | Test and evidence evaluation |
| `ekta.documentation` | Technical and user documentation |
| `ekta.data` | Data analysis and quality |
| `ekta.operations` | Repository and workflow operations |
| `ekta.security` | Security and policy review |

All profiles begin as `registered`; no agent is marked `available` in this initial catalog.

## Target request lifecycle

`INTAKE → CLASSIFY → DECOMPOSE → ROUTE → PLAN → AUTHORIZE → EXECUTE → VERIFY → EVIDENCE → HANDOFF`

1. Intake normalizes the request and identifies repository scope.
2. Classification selects a task type and risk tier.
3. Decomposition creates bounded tasks with acceptance criteria.
4. Routing selects agents whose declared roles and dependencies match.
5. Planning uses the existing deterministic workflow planner.
6. Authorization checks grants external to the agent profile.
7. Execution occurs only through a separately approved execution broker.
8. Verification evaluates outputs against acceptance criteria.
9. Evidence records source references, commit IDs, test outputs and artifact hashes.
10. Handoff reports status, deviations and next action.

## Execution phases

| Phase | Scope | Acceptance |
|---|---|---|
| A | Profile registry and schemas | Registry/schema validation and duplicate/reference checks |
| B | Runtime registry loader and read-only API | Agent inventory endpoint and contract tests |
| C | Task router and orchestration integration | Deterministic routing and DAG plan |
| D | Job ledger and event journal | Durable run IDs, cancellation and audit history |
| E | Permission broker and approval service | External grants, revocation and approval evidence |
| F | Isolated execution workers | Sandboxed tool execution, limits and containment |
| G | Evaluation and observability | Traceable outcomes, metrics and evidence bundles |
| H | Specialist adapters | Individually reviewed and verified integrations |

## Acceptance invariants

- Agent profiles cannot grant permissions to themselves.
- Agent output is untrusted input to downstream agents and tools.
- No execution from a profile or registry record alone.
- No default write, merge, deployment, publish, flashing or physical device-control authority.
- Every write is scoped to an approved target and isolated branch.
- Shared canonical writes use single-writer coordination.
- Every completion claim is tied to exact evidence.
- Failed, missing and unexecuted evidence remains FAIL, BLOCKED or NOT_RUN.
- Existing projects, PRs, taxonomy IDs and source records are preserved.

## Current limitations

This change establishes the profile catalog and machine-readable contracts only. It does not yet add a runtime AgentRegistry loader, agent inventory API, model adapter, autonomous task loop, persistent queue, execution broker, sandbox, credential service, or live multi-agent execution. Those are subsequent phases and must have focused tests and security review.

## Operator quick start

Inspect `orchestration/agents.yml`, validate profile objects against `schemas/agent-profile.schema.json`, and validate task envelopes against `schemas/agent-task.schema.json`. Use `docs/PLUGIN_ORCHESTRATION/README.md` for current workflow planning boundaries.
