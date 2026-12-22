# EKTA WORLD: The Lost Core
**Project ID:** EKTA-WORLD-RETRO-0001  
**Status:** IMPLEMENTED — browser gameplay candidate v0.3; automated collision/save tests added; current-head CI pending; physical browser/device QA NOT RUN  
**Parent:** EKTA World / EKTA Media & Motion Foundry

## Purpose
An original, offline-first 16-bit-inspired platform game. It is a sibling experience to the isometric EKTA World knowledge interface, not a replacement for it. Game source is under apps/ekta-world-retro/; the knowledge-world app remains under runtime/web/.

## Play
Open apps/ekta-world-retro/index.html in a modern browser. It has no network requests, CDN, imported font, external asset or build step. Audio is synthesized with Web Audio after a user gesture. Logical canvas is 320×224.

- Keyboard: arrows/A-D move, X jump, Z attack, P/Escape pause, Enter start.
- Touch: left/right, attack, jump and an on-screen pause button; modal overlays take precedence over gameplay controls.
- Gamepad: first connected controller, left stick/D-pad, A jump, X attack, Start begins from title, pauses during play and resumes from pause; physical compatibility remains unverified.
- Save: versioned LocalStorage checkpoint stores stage, score and health at the start of the current stage. Continue validates the record and restores that stage; enemy/pickup/boss positions are reinitialized.
- Worlds: Verdant Ruins, Neon Foundry and Abyss Core. The third world includes the Null Architect boss and aimed projectiles.

## v0.3 engineering
The candidate includes a procedural two-pose EKO walk cycle and adds axis-separated platform collision response (top, underside and side), world-edge clamps, AABB combat hitboxes, bounded hover/chase behavior, stage transient resets, input cleanup, safer Gamepad access and validated checkpoint loading. The headless suite now covers collision geometry, coyote time, save validation and stage reset. CI must pass on the final candidate SHA before merge.

## Relationship and boundaries
The game is a separate entertainment mode. It must not mint canonical knowledge IDs, mutate repository data, execute agents or imply that game achievements are verified EKTA delivery. The browser build is Genesis-inspired, not a native Genesis ROM. SGDK/68000 production is a separate target in docs/MEDIA_MOTION_FOUNDRY/RETRO_16BIT_SDK.md.

## License and provenance
Game code, names, visual primitives and synthesized sound patterns are original contributions, distributed under EKTA's declared Apache-2.0 license, subject to repository LICENSES.md. No proprietary ROMs, BIOS, SDK or commercial game assets are included.

## Status vocabulary
- IMPLEMENTED: present in repository source.
- VALIDATED: passed a named reproducible test with evidence.
- NOT RUN: no corresponding test evidence.
- PARTIAL: only a subset is present.
- PROPOSED: roadmap item, not an available feature.

Do not upgrade browser/device, audio, gamepad, accessibility, performance or hardware compatibility claims without evidence.
