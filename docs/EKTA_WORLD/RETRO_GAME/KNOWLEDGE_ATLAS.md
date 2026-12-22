# Retro Game Development Knowledge Atlas
**ID:** EKTA-WORLD-RETRO-KA-0001 · **Revision:** 0.2

## Core concepts
| Concept | Meaning | EKTA application |
|---|---|---|
| Logical resolution | Internal pixel grid independent of display size | 320×224 framebuffer |
| Nearest-neighbor scaling | Integer-like pixel enlargement without interpolation blur | CSS image-rendering: pixelated |
| Fixed timestep | Simulation advances in fixed time quanta | 1/60-second update accumulator |
| Delta time | Elapsed presentation time | Used only to feed the accumulator |
| Coyote time | Brief jump grace after leaving a ledge | Six update frames in prototype |
| Input buffer | Store a jump press briefly until landing | Eight update frames in prototype |
| Parallax | Background layers move at different camera rates | Three procedural background layers |
| Hit stop/shake | Short visual feedback after impact | Camera shake; hit-stop is not yet implemented |
| Invulnerability window | Temporary damage immunity after a hit | Frame counter on player |
| State machine | Explicit title/play/pause/end states | Main mode variable |
| Local persistence | Save browser state locally | LocalStorage checkpoint |
| Procedural sprite | Runtime-drawn character/enemy geometry | Original EKO and enemy primitives |\n| Patrol bounds | Minimum/maximum horizontal coordinates for an enemy | Per-enemy stage-specific min/max range |\n| Hover phase | Oscillating movement state | Bounded drone/wraith vertical movement around baseY |\n| Stun/recoil | Short interruption and pushback after a hit | Guard/enemy hit response |\n| Aimed projectile | Projectile velocity calculated from target vector | Null Architect attack pattern |\n| Headless smoke test | Runtime logic test with browser APIs stubbed | Node VM boot/frame/HUD/save/continue harness |
| FM/PSG-inspired audio | Synthesized sound timbres evoking classic consoles | Web Audio oscillators; not chip emulation |

## Genesis hardware facts versus this prototype
The real Mega Drive/Genesis has a Motorola 68000 main CPU, a Z80 audio subsystem, a VDP, and YM2612 FM plus PSG sound generation. A browser Canvas game does not execute on those components. The project keeps a distinct native path in `docs/MEDIA_MOTION_FOUNDRY/RETRO_16BIT_SDK.md`.

## Design vocabulary
- **Stage:** bounded gameplay region with its own palette, enemies and route.
- **Encounter:** a timed or spatial challenge involving enemies/hazards.
- **Boss gate:** progression condition preventing exit until boss defeat.
- **Pickup:** collectible object that changes score or state.
- **Spawn:** safe initial player position.
- **Checkpoint:** recoverable progress record, scoped to a save schema/version.
- **Telemetry:** measurement evidence; not enabled in the offline prototype.
- **Frame budget:** available work within a simulation/render interval.

## Common failure modes
- Frame-dependent physics tied directly to monitor refresh.
- Collision tunneling or incorrect landing after large delta spikes.
- Input buffer never cleared or consumed twice.
- Save records trusted without validation.
- Boss can be bypassed or exit can trigger before defeat.\n- Stage checkpoint is written before the stage index advances, causing Continue to repeat the previous region.
- Audio starts before a user gesture and is silently blocked.
- Touch buttons do not release after pointer cancellation.
- Pixel art blurred by browser interpolation.
- Claims of hardware accuracy based only on canvas dimensions.

## Source and research references
- SGDK: https://github.com/Stephane-D/SGDK
- SGDK API docs: https://stephane-d.github.io/SGDK/
- Raster Scroll Mega Drive graphics guide: https://rasterscroll.com/mdgraphics/
- MD/Genesis development collection: https://github.com/And-0/awesome-megadrive
- MDN Canvas 2D: https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API
- MDN Web Audio: https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API
- MDN requestAnimationFrame: https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame
- MDN Gamepad API: https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API
- MDN Web Storage: https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage

Reference links are research entry points, not proof that each upstream project or API was revalidated for this release. Record versions and access dates when incorporating external material.
