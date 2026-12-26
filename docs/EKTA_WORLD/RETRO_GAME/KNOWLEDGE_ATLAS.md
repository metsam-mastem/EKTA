# Retro Game Development Knowledge Atlas
**ID:** EKTA-WORLD-RETRO-KA-0001 · **Revision:** 0.3

## Core concepts
| Concept | Meaning | EKTA application |
|---|---|---|
| Logical resolution | Internal pixel grid | 320×224 canvas |
| Nearest-neighbor scaling | Preserve crisp pixel edges | CSS pixelated rendering |
| Fixed timestep | Simulation advances in fixed quanta | 1/60-second accumulator |
| Coyote time | Grace period after leaving a ledge | Six update frames |
| Input buffer | Hold a jump press briefly until eligible | Eight update frames |
| Parallax | Background layers move at different rates | Three procedural layers |
| AABB | Axis-aligned bounding rectangle | Player, enemy, boss and projectile hitboxes |
| Broad/narrow phase | Candidate filtering then exact overlap test | Small fixed entity count uses direct AABB checks |
| Collision response | Correct position/velocity after overlap | Separate horizontal and vertical platform resolution |
| Landing crossing | Previous bottom crosses platform top while descending | Snap player to platform top |
| Underside collision | Player top crosses platform bottom while ascending | Stop upward velocity below platform |
| Side blocking | Horizontal movement overlaps a platform while vertically aligned | Resolve against left/right platform face |
| Invulnerability window | Temporary immunity after damage | Player frame counter |
| Checkpoint schema | Versioned persisted progress contract | LocalStorage version 1, validated on read |
| Test seam | Explicitly gated test access to private runtime state | window.__EKTA_TEST__ only in headless harness |

## Hardware distinction
A Mega Drive/Genesis has a 68000 main CPU, Z80 audio subsystem, VDP, YM2612 FM and PSG. Canvas/Web Audio does not emulate those chips. The native SGDK target is separate.

## Known failure modes and mitigations
- **Frame-dependent motion:** fixed-step accumulator; still requires browser performance measurement.
- **Tunneling/penetration:** axis-separated resolution and crossing tests; extreme-velocity/fuzz testing remains future work.
- **One-way platform ambiguity:** current solids block top, underside and sides; no one-way platform type is defined.
- **Input stuck after focus loss:** clear key, pointer-mapped and gamepad edge state on blur; physical touch interruption still needs device QA.
- **Corrupt save:** validate schema/version/types and clamp numeric ranges.
- **Stale stage timers:** reset transient player state on load.
- **Boss projectile lingering after defeat:** clear projectiles on boss defeat.
- **Gamepad mapping differences:** standard mapping assumption; test across devices before compatibility claims.
- **Audio autoplay restrictions:** create/resume AudioContext on user interaction.
- **Hardware overclaim:** keep browser and SGDK claims separate.

## Research references
- MDN 2D collision detection: https://developer.mozilla.org/en-US/docs/Games/Techniques/2D_collision_detection
- MDN Canvas optimization: https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Optimizing_canvas
- MDN requestAnimationFrame: https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame
- SGDK: https://github.com/Stephane-D/SGDK
- SGDK API docs: https://stephane-d.github.io/SGDK/
- Mega Drive graphics guide: https://rasterscroll.com/mdgraphics/
- Mega Drive development collection: https://github.com/And-0/awesome-megadrive

References are research entry points, not proof of validation for this candidate.
