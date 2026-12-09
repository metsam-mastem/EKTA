# Project Continuity

This directory contains durable project context intended to make EKTA resumable without any ChatGPT conversation, model memory or temporary agent session.

- [Conversation context archive](CHAT_SESSION_ARCHIVE_2026-11-24.md) — decisions, project facts, work history and open tasks captured from the current work session.
- [Agent onboarding](AGENT_ONBOARDING.md) — how a new human or AI contributor must inspect, implement, test and hand off work.
- [Recovery runbook](RECOVERY_RUNBOOK.md) — clean clone, restore and chat-deletion procedure.
- [Continuity manifest](CONTINUITY_MANIFEST.yml) — machine-readable entry points, constraints and verification state.
- [Orchestration plan](ORCHESTRATION_PLAN.md) — dependency-aware work packages, parallel tracks and delivery gates.

The archive is a structured summary, not a verbatim transcript. Git history and approved project artifacts remain authoritative. Always refresh live branch, PR and CI status before resuming.

## Automated integrity check

Run `python tools/validate_continuity.py` from the repository root. CI executes this check to ensure required handoff files and manifest references remain present. It verifies structural completeness; it does not prove a human can successfully restore the project.

## Hardware engineering session archive — 2026-12-09

- [HES session archive](CHAT_SESSION_ARCHIVE_2026-12-09_HES.md) — user intent, architecture decision proposal, four ecosystem roles, HES modules, preservation constraints, repository baseline, exact CI evidence and chat-independent restart instructions.
- [HES charter](../HARDWARE_ENGINEERING/README.md) — scope, principles, boundaries and acceptance criteria.
- [HES architecture](../HARDWARE_ENGINEERING/ARCHITECTURE.md) — logical architecture, adapter contract, digital twin and safety policy.
- [HES research plan](../HARDWARE_ENGINEERING/RESEARCH_PLAN.md) — lawful reverse-engineering program for Altium, Proteus, Arduino and Raspberry Pi.
- [HES roadmap](../HARDWARE_ENGINEERING/ROADMAP.md) — phased delivery and evidence gates.

This archive is structured, not a verbatim transcript. HES remains a proposal until reviewed; product research and implementation are not complete.


- [Altium Designer research dossier](../HARDWARE_ENGINEERING/ALTIUM_DESIGNER_DOSSIER.md)
- [Proteus research dossier](../HARDWARE_ENGINEERING/PROTEUS_DOSSIER.md)
- [Arduino research dossier](../HARDWARE_ENGINEERING/ARDUINO_DOSSIER.md)
- [Raspberry Pi research dossier](../HARDWARE_ENGINEERING/RASPBERRY_PI_DOSSIER.md)
- [HES primary source register](../HARDWARE_ENGINEERING/SOURCE_REGISTER.md)
