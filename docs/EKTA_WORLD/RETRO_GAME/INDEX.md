# EKTA WORLD Retro Game — Project Index

| Artifact | Purpose |
|---|---|
| [Playable HTML](../../../apps/ekta-world-retro/index.html) | Standalone offline browser game |
| [README](README.md) | Scope, controls, integration boundaries |
| [Game Design](GAME_DESIGN.md) | Game concept, stages, player verbs, progression |
| [Technical Architecture](TECHNICAL_ARCHITECTURE.md) | Runtime, engine and invariants |
| [Production Workflow](PRODUCTION_WORKFLOW.md) | Studio roles, prompts and delivery lifecycle |
| [Knowledge Atlas](KNOWLEDGE_ATLAS.md) | Concepts, terminology, hardware distinctions and references |
| [QA and Release](QA_AND_RELEASE.md) | Verification matrix and release gates |
| [Release Notes](RELEASE_NOTES.md) | Versioned gameplay changes and known limits |
| [Chat Session Record](CHAT_SESSION_RECORD.md) | User brief, decisions and handoff |

## Delivery state
- v0.1: merged into main through PR #405.
- v0.2: gameplay-engine candidate in PR #407; all three exact-head GitHub Actions workflows passed before documentation cleanup.
- v0.2 adds stage-specific layouts, enemy AI variants, boss projectile combat and checkpoint transition fix.
- Node VM headless smoke test is part of the automated contract suite.
- Browser/device tests: NOT RUN.
- Gamepad API: first-controller support implemented; physical controller compatibility NOT RUN.
- Stage checkpoint save/continue is implemented; browser persistence QA NOT RUN.
- Authentic Genesis ROM: separate SGDK workstream; not part of this browser build.

This index is intentionally evidence-aware. The existence of a source file does not imply full product readiness.
