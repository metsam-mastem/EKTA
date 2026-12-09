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

## Hardware & Embedded Systems Engineering (HES)

- [HES charter and domain index](../HARDWARE_ENGINEERING/README.md) — proposed scope, module boundaries and acceptance criteria.
- [HES architecture](../HARDWARE_ENGINEERING/ARCHITECTURE.md) — shared EKTA semantic core and replaceable external engineering engines.
- [HES research plan](../HARDWARE_ENGINEERING/RESEARCH_PLAN.md) — source-backed, license-aware study plan for Altium, Proteus, Arduino and Raspberry Pi.
- [HES session archive](CHAT_SESSION_ARCHIVE_2026-12-09_HES.md) — durable request, decisions, limitations and continuation steps.
- [Plugin orchestration contract](../PLUGIN_ORCHESTRATION/README.md) — registry and plan-only workflow boundary.

HES was added to main in PR #70. Research dossiers are initial/limited; adapters, tool execution, firmware flashing and physical verification are not implemented. Refresh the live PR/CI state before continuing.
