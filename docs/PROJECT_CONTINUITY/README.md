# Project Continuity

This directory contains durable project context intended to make EKTA resumable without any ChatGPT conversation, model memory or temporary agent session.

- [Conversation context archive](CHAT_SESSION_ARCHIVE_2026-11-24.md) — decisions, project facts, work history and open tasks captured from the current work session.
- [Agent onboarding](AGENT_ONBOARDING.md) — how a new human or AI contributor must inspect, implement, test and hand off work.
- [Recovery runbook](RECOVERY_RUNBOOK.md) — clean clone, restore and chat-deletion procedure.
- [Continuity manifest](CONTINUITY_MANIFEST.yml) — machine-readable entry points, constraints and verification state.
- [Orchestration plan](ORCHESTRATION_PLAN.md) — dependency-aware work packages, parallel tracks and delivery gates.
- [PAPERFORGE context and continuity handoff](../PAPERFORGE_ATLAS/CONTEXT_HANDOFF_2026-12-10.md) — architecture decisions, scope, research findings, maturity limits and next tasks for the paper/printing/color domain.

The archive is a structured summary, not a verbatim transcript. Git history and approved project artifacts remain authoritative. Always refresh live branch, PR and CI status before resuming.

## Automated integrity check

Run `python tools/validate_continuity.py` from the repository root. CI executes this check to ensure required handoff files and manifest references remain present. It verifies structural completeness; it does not prove a human can successfully restore the project.

## Human–AI collaboration method

- [Human–AI Collaboration Engineering](../HUMAN_AI_COLLABORATION/README.md) — collaboration model, operating protocol, reconstructed formation history, memory/context governance, learning guide, gap analysis and evaluation.
- This specialization supplements existing continuity and DAEES contracts. The repository remains canonical project memory; account personalization memory and chat history are not complete project archives.


## EKTA Git Ecosystem continuity

See [EKTA Git Ecosystem](../EKTA_GIT_ECOSYSTEM/README.md) and the [2026-12-19 session decision archive](../EKTA_GIT_ECOSYSTEM/CHAT_SESSION_ARCHIVE_2026-12-19.md) for the approved configuration, repository inventory, architecture, backup gates and migration plan.
