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
| [Chat Session Record](CHAT_SESSION_RECORD.md) | User brief, decisions and handoff |

## Delivery state\n- Gameplay engine v0.2: stage-specific layouts, enemy AI variants, boss projectile combat and checkpoint transition fix merged through PR (see current release history).\n- Headless Node VM smoke test: added to automated contract suite.
- Browser source: merged into main through PR #405.
- Documentation pack: merged into main through PR #405.
- Static contract tests and CI workflow: merged; exact-head contract workflow PASS.
- Browser/device tests: NOT RUN.
- Gamepad API: first-controller support implemented; physical controller compatibility NOT RUN.
- Stage checkpoint save/continue is implemented; browser persistence QA NOT RUN.
- Authentic Genesis ROM: separate SGDK workstream; NOT part of this browser build.

This index is intentionally evidence-aware. The existence of a source file does not imply full product readiness.
