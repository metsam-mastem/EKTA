# Technical Architecture — Browser Retro Runtime
**ID:** EKTA-WORLD-RETRO-ARCH-0001 · **Revision:** 0.3

## Runtime
Single self-contained HTML document. Canvas 2D renders a 320×224 logical framebuffer with nearest-neighbor scaling. No remote runtime assets, CDN, network fetch, account access or repository writes.

## Subsystems
- **Loop:** requestAnimationFrame presentation; fixed 1/60-second simulation accumulator; elapsed-time clamp on tab resume.
- **Input:** keyboard, pointer/touch (including a dedicated pause button) and first connected Gamepad API controller. Start begins from title, toggles pause during play and resumes from pause; blur clears held and buffered input.
- **Player physics:** acceleration/friction, gravity, capped vertical velocity, axis-separated horizontal and vertical platform resolution, top landing, underside collision, side blocking, world-edge clamps, six-frame coyote window and eight-frame jump buffer.
- **Combat:** directional melee hitboxes, enemy/boss AABB checks, invulnerability cooldown, enemy stun/recoil, boss health and aimed projectile hitboxes.
- **World:** three stage layouts, stage-specific enemies, collectibles, exit gate, boss encounter and bounded enemy movement.
- **Rendering:** procedural original shapes, a velocity-driven EKO walk cycle, parallax layers, stage palettes, HUD and camera shake.
- **Audio:** Web Audio oscillators/envelopes, created or resumed after user interaction.
- **Persistence:** versioned LocalStorage checkpoint schema. Loading validates version and field types, clamps score/health and rejects invalid stage values. Restore is a stage-start checkpoint, not a full simulation snapshot.
- **Test seam:** test-only hooks are exposed only when the explicit window.__EKTA_TEST__ flag is set; normal play does not publish debug hooks.

## Collision model
Player motion is resolved in two passes:
1. Apply horizontal displacement and resolve side overlap against solid platform AABBs.
2. Apply vertical displacement; downward crossing resolves to platform top, upward crossing resolves below platform underside. The floor is a separate lower bound.
Enemy, boss and projectile contact uses AABB hitboxes. These are deliberately simpler than pixel-perfect sprite collision.

## Invariants
1. The game is an optional entertainment surface, not canonical EKTA knowledge.
2. No third-party runtime dependency or external network access.
3. Save data is untrusted local input and must be schema-checked.
4. The browser build is not a native Genesis ROM.
5. The test hook is disabled unless explicitly enabled by the headless harness.
6. No analytics, account tokens, agent execution or repository writes from the game.

## Browser versus Genesis hardware
The canvas dimensions and palette are creative constraints, not hardware emulation. The browser does not enforce VDP palette/sprite limits, VRAM layout, DMA, Z80/FM registers or 68000 timing. Web Audio is not a YM2612/PSG implementation.

## v0.3 engineering notes
Added two-axis platform response, underside and side collision, world bounds, consistent AABB combat checks, safer Gamepad property access, blur input cleanup, versioned checkpoint validation, clean stage transient reset and bounded hover/chase movement. The headless harness now probes collision and checkpoint invariants. It still cannot prove browser rendering, audio output, touch ergonomics, controller compatibility or sustained 60 FPS.

## Roadmap
- Real browser automation and full title-to-ending playthrough.
- Deterministic seeded worlds and replayable input traces.
- Input remapping, reduced motion and accessibility review.
- Sprite atlas/palette tooling and original asset pipeline.
- Separate SGDK native ROM build and emulator/hardware evidence.
