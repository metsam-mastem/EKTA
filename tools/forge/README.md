# EKTA Forge — Planner Runtime v1

Forge is a deterministic, standard-library-only task planner for EKTA. It complements PMCS/UPDS and does not replace them.

## Safety boundary

Version 1 is read-only with respect to the task registry and repository. It validates a JSON workstream registry, checks dependency integrity and cycles, and emits a prioritized plan. It does **not** execute shell commands, mutate task states, call APIs, download artifacts, edit Git, or merge pull requests.

## Quick start

From the repository root:

~~~bash
python tools/forge/forge.py validate
python tools/forge/forge.py plan --limit 5
python tools/forge/forge.py status
~~~

Use another registry with --registry path/to/registry.json. Save a derived plan with --output build/forge-plan.json; it never overwrites the source registry.

## Task lifecycle

BACKLOG → READY → IN_PROGRESS → DONE

Other holding states: BLOCKED, NOT_RUN. A task enters the ready queue only when its status is BACKLOG/READY and all dependencies are DONE. A DONE task must carry referenced PASS evidence. Dependencies are validated as a directed acyclic graph.

## Scheduling

The transparent heuristic is priority × impact ÷ effort × risk_weight.

Risk weights: LOW 1.00, MEDIUM 0.95, HIGH 0.85, CRITICAL 0.70. The score is a sorting aid, not authorization or an automatic decision. Human-approval tasks are marked in the plan and must not be executed by an automated runner.

## Commands

- validate: validate registry shape, references and dependency graph.
- plan: emit ready queue, blockers, active work and recommended batch.
- status: emit counts by task state.

## Planned, not yet implemented

Run ledger, append-only evidence history, stale-evidence detection, capability allowlist, sandboxed execution, retries, multi-agent assignment and Workbench UI are later milestones. Do not describe them as available in v1.
