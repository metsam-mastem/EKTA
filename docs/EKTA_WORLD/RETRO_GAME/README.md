# EKTA WORLD: The Lost Core
**Project ID:** EKTA-WORLD-RETRO-0001  
**Status:** IMPLEMENTED — browser gameplay build v0.2; headless runtime smoke and static CI tests PASS; physical browser/device QA NOT RUN  
**Parent:** EKTA World / EKTA Media & Motion Foundry

## Purpose
A standalone, original, offline-first 16-bit-inspired action platform game. It is a sibling experience to the existing isometric EKTA World knowledge interface, not a replacement for it. The game lives under `apps/ekta-world-retro/`; the knowledge-world app remains under `runtime/web/`.

## Play
Open `apps/ekta-world-retro/index.html` directly in a modern browser. It has no network requests, CDN, imported font, external asset, or build step. Audio is synthesized with Web Audio after a user gesture. The logical canvas is 320×224 and is scaled with pixelated rendering.

- Keyboard: arrows or A/D to move, X to jump, Z to attack, P/Escape to pause, Enter to start.
- Touch: on-screen left/right, attack and jump buttons.
- Gamepad: standard Gamepad API polling supports the first connected controller, left stick/D-pad, A (jump), X (attack), and Start (pause). Controller/browser compatibility still requires device testing.
- Save: checkpoint button stores stage, score and health in LocalStorage; Continue restores the saved stage-start checkpoint. Enemy/pickup/boss state is reset on restore. Cross-device sync is not provided.
- Worlds: Verdant Ruins, Neon Foundry, Abyss Core. Each stage has its own platform layout and enemy roster. Scouts patrol, hoppers bob, drones and wraiths hover/chase, and guards take two hits. The third world includes the Null Architect boss, a health bar and aimed projectile attacks.

## Relationship to EKTA World
The game is a separate entertainment mode. It must not mint canonical knowledge IDs, mutate repository data, execute agents, or imply that game achievements are verified EKTA project delivery. The isometric world remains the read-only knowledge navigation surface defined in `../ARCHITECTURE.md`. The existing Knowledge World navigation links to `/retro-game/`; the FastAPI runtime serves this static game path.

## Scope and limits
The v0.2 repository slice includes the single-file game, stage-specific encounter layouts, enemy behavior variants, boss projectile combat, headless runtime smoke tests and the documentation/validation package. It does not claim authentic Mega Drive hardware compatibility: HTML Canvas and Web Audio are a modern browser runtime with a Genesis-inspired aesthetic. Native SGDK/68000 ROM production is a separate target documented in `../../MEDIA_MOTION_FOUNDRY/RETRO_16BIT_SDK.md`.

## License and provenance
All game code, names, visual primitives, and synthesized sound patterns in this project are original contributions. The project is distributed under EKTA's declared software license, Apache-2.0, subject to repository `LICENSES.md`. No Sega trademarks, ROMs, BIOS, proprietary SDK, or commercial game assets are included. "Genesis-inspired" describes broad technical/aesthetic inspiration, not affiliation or endorsement.

## Status vocabulary
- IMPLEMENTED: present in repository source.
- VALIDATED: passed a named, reproducible test with evidence.
- NOT RUN: no corresponding test evidence.
- PARTIAL: only a subset is present.
- PROPOSED: roadmap item, not an available feature.

Do not upgrade the browser/device, audio, gamepad, accessibility, performance, or hardware compatibility status without evidence.
