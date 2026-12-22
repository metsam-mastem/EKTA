# EKTA Agent Ecosystem

**Version:** 0.2.0  
**Maturity:** IMPLEMENTED foundation — profile registry, descriptor factory and plan-only routing  
**Execution status:** NOT ENABLED

## Purpose

Define a governed multi-agent system for EKTA. Agents are specialized, versioned workers that consume typed task envelopes, request bounded capabilities, delegate through the existing workflow planner, and return evidence-linked results.

This subsystem extends the existing Plugin Orchestration control plane. It does not create a second plugin runtime, permission authority, workflow engine, knowledge store, or project governance model.

## Existing foundations reused

- `runtime/ekta_runtime/plugin_orchestrator.py`: deterministic DAG planning and capability checks.
- `runtime/ekta_runtime/agent_factory.py`: validated artifact generation and deterministic plan-only agent routing.
- `orchestration/plugins.yml`: plugin and tool adapter inventory.
- `orchestration/agents.yml`: canonical agent profile registry.
- `schemas/agent-profile.schema.json` and `schemas/agent-task.schema.json`: canonical contracts.
- `AGENTS.md`: repository contribution and evidence policy.

## Artifact generation

See [Factory & Runtime](FACTORY_RUNTIME.md). AFR generates proposed descriptors for agents, bots, scripts and workflows. Generated artifacts are not installed, executed or written to canonical paths automatically.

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

All profiles begin as `registered`; registration is not runtime availability or execution authorization.

## Target request lifecycle

`INTAKE → CLASSIFY → DECOMPOSE → ROUTE → PLAN → AUTHORIZE → EXECUTE → VERIFY → EVIDENCE → HANDOFF`

Execution and authorization stages remain disabled until their dedicated controls exist.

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

AFR v0.1.0 adds descriptor generation and deterministic plan-only routing. It does not implement model adapters, autonomous task loops, persistent queues, execution broker, sandbox, credential service, bot transport, script execution or live multi-agent execution.

## Operator quick start

```python
from pathlib import Path
from ekta_runtime.agent_factory import AgentFactory, AgentRuntime

root = Path(".")
factory = AgentFactory(root)
proposal = factory.generate("agent", "domain analyst", "Analyze a bounded engineering domain.")
plan = AgentRuntime(root).plan("Inspect a schema", ["INSPECT"])
print(proposal)
print(plan)
```

Validate profiles against `schemas/agent-profile.schema.json` and task envelopes against `schemas/agent-task.schema.json`. Use `docs/PLUGIN_ORCHESTRATION/README.md` for workflow planning boundaries.


## Agent Skills compatibility research

The repository now includes a research and compatibility dossier for the open Agent Skills format:
- [Agent Skills research index](../AGENT_SKILLS_STANDARD/README.md)
- [Full Persian research dossier](../AGENT_SKILLS_STANDARD/RESEARCH_DOSSIER_FA.md)

This is a documentation-only compatibility proposal. It reuses the existing agent profiles, HES skill specifications, Plugin Orchestration and Universal Intelligence Evolution ownership. It does not create a parallel skill registry, grant tool permissions, or enable script execution.


## ECP 2.0 operating protocol and onboarding

Use [ECP 2.0](../HUMAN_AI_COLLABORATION/ECP_2.0/README.md) as the interaction and delivery protocol for substantial cross-domain work. Start with its [operating runbook](../HUMAN_AI_COLLABORATION/ECP_2.0/OPERATING_RUNBOOK_FA.md), apply the [authorization policy](../HUMAN_AI_COLLABORATION/ECP_2.0/AUTONOMY_AND_AUTHORIZATION.md), and use the [work-package integration contract](../HUMAN_AI_COLLABORATION/ECP_2.0/WORK_PACKAGE_INTEGRATION.md) when producing canonical Agent Task envelopes. The reusable procedure is packaged as [ekta-collaboration-protocol Skill](../../.agents/skills/ekta-collaboration-protocol/SKILL.md). Skill metadata does not enable execution or grant capabilities.
