# EKTA World

EKTA World contains two connected but separate experiences:

1. **Knowledge World** — the read-only isometric interface at `runtime/web/world.html`, served at `/world`. It navigates existing EKTA knowledge and subsystem projections.
2. **Retro Game** — the standalone action platformer **EKTA WORLD: The Lost Core** at `apps/ekta-world-retro/index.html`, served at `/retro-game/`. It is an offline-capable browser game with its own local save data.

## Relationship and boundaries
The retro game is linked from the Knowledge World navigation and served by the existing EKTA FastAPI runtime as a static application. The two experiences do not share canonical write paths. Game progress is local browser state and is not an EKTA knowledge record, task completion, project delivery or agent execution.

The game is not a native Sega Mega Drive/Genesis ROM. The separate SGDK build path is documented in [Retro 16-bit SDK](../MEDIA_MOTION_FOUNDRY/RETRO_16BIT_SDK.md).

## Documentation
See [Retro Game project index](RETRO_GAME/INDEX.md) for the GDD, architecture, prompts, knowledge atlas, QA and conversation record.
