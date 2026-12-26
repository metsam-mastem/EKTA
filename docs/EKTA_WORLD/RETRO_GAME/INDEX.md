# EKTA WORLD Retro Game — Project Index

| Artifact | Purpose |
|---|---|
| [Playable HTML](../../../apps/ekta-world-retro/index.html) | Standalone offline browser game |
| [README](README.md) | Scope, controls and integration boundaries |
| [Game Design](GAME_DESIGN.md) | Concept, stages, player verbs and progression |
| [Technical Architecture](TECHNICAL_ARCHITECTURE.md) | Runtime, physics, persistence and invariants |
| [Production Workflow](PRODUCTION_WORKFLOW.md) | Studio roles, prompts and delivery lifecycle |
| [Knowledge Atlas](KNOWLEDGE_ATLAS.md) | Concepts, terminology, hardware distinctions and references |
| [QA and Release](QA_AND_RELEASE.md) | Verification matrix and release gates |
| [Release Notes](RELEASE_NOTES.md) | Versioned changes and known limits |
| [Chat Session Record](CHAT_SESSION_RECORD.md) | User brief, decisions and handoff |

## Delivery state
- v0.1: merged into main through PR #405.
- v0.2: gameplay content, enemy AI and boss combat candidate.
- v0.3: physics/collision and persistence hardening candidate in PR #407; current-head CI pending.
- Added headless tests for platform collision, coyote time, save validation and stage transient reset.
- Browser/device, audio, touch ergonomics and physical controller tests: NOT RUN.
- Native Genesis ROM: separate SGDK workstream.

The presence of source code is not proof of product readiness. Use the QA matrix and exact candidate commit for evidence.
