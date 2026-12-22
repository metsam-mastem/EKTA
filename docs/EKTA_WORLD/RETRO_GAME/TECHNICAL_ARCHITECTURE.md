# Technical Architecture — Browser Retro Runtime
**ID:** EKTA-WORLD-RETRO-ARCH-0001 · **Revision:** 0.2

## Runtime
The deliverable is a single HTML document with inline CSS and JavaScript. Canvas 2D draws a 320×224 logical framebuffer. CSS scales the canvas and requests nearest-neighbor pixel rendering. No external URL is fetched.

## Main subsystems
- **Game loop:** requestAnimationFrame presentation with an accumulator and fixed 1/60-second simulation updates.
- **Input:** keyboard and pointer events; touch buttons map to the same action keys.
- **Player controller:** acceleration, friction, gravity, platform collision, coyote time, jump buffering, directional melee hit checks and damage cooldown.
- **World data:** three stage-specific platform layouts, typed enemy instances with patrol bounds/phase/stun state, collectible instances, stage exit, boss state and aimed boss projectiles.
- **Renderer:** procedural original shapes, three parallax layers, stage palette, player/enemy/boss sprites, HUD and hit shake.
- **Audio:** Web Audio oscillators and gain envelopes; audio context is created/resumed after interaction.
- **Persistence:** versioned LocalStorage checkpoint record restores stage, score and health at the start of the saved stage. Enemy/pickup/boss state is reinitialized. This is device/browser-local, not an EKTA canonical artifact.
- **Gamepad:** polls the first connected browser Gamepad; left stick/D-pad control movement and face/Start buttons map to jump, attack and pause.\n- **Enemy AI:** patrol bounds, per-type phase movement, bounded hover/chase behavior and temporary stun/recoil.\n- **Boss combat:** periodic aimed projectile spawning, projectile lifetime/bounds, player hit detection, boss health and exit lock.

## Invariants
1. Presentation state is not canonical EKTA knowledge.
2. Game code must remain offline-capable and must not add third-party runtime dependencies.
3. Assets and audio must be original or have recorded compatible rights.
4. Save data is untrusted local input; validate shape and clamp values before use when loading.
5. The browser build is not a native Genesis ROM and must not be represented as hardware-compatible.
6. No analytics, account tokens, remote calls, agent execution or repository writes are allowed from the game.

## Hardware-inspired constraints versus browser reality
The 320×224 canvas and constrained palette are design constraints. Canvas does not enforce a Genesis VDP palette, sprite-per-line limits, VRAM layout, DMA budget, Z80/FM chip register behavior or 68000 instruction timing. Web Audio synthesis is stylistic emulation, not an implementation of the YM2612 or PSG hardware.

## v0.2 engineering notes\nThe simulation continues to use a fixed 1/60-second accumulator. Flying enemy vertical motion is anchored to a base height to avoid unbounded drift. Stage gate checkpoint order is load-next-stage then persist, so Continue resumes the unlocked stage rather than the previous one. A Node VM smoke harness stubs browser APIs to exercise boot, frame loop, HUD, save and continue; this does not replace real browser rendering or device QA.\n\n## Proposed evolution
- Extract engine modules only when build/test tooling and packaging provide clear value.
- Introduce deterministic seeded world data and replayable input traces.
- Add an accessible input remapping/settings panel.
- Expand Gamepad API device coverage and add browser/device integration tests.
- Add asset manifests, palette validation and sprite-sheet tooling.
- Add optional integration launcher from the existing EKTA World interface without coupling game saves to canonical repositories.
- Keep an independent SGDK target for authentic hardware builds.
