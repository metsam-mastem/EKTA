# Game Design Document — The Lost Core
**ID:** EKTA-WORLD-GDD-0001 · **Version:** 0.2.0

## High concept
EKO, a small memory-recovery explorer, crosses three damaged regions to restore the Lost Core. Each region is a compact side-scrolling platforming challenge with traversal, hostile machines, collectible memory shards and an exit gate. The third region ends in a boss encounter.

## Creative pillars
1. **Readable action:** clear silhouettes, high-contrast hazards and responsive movement.
2. **Compact discovery:** short stages, elevated routes, visible pickups and a clear exit.
3. **Original retro identity:** limited-color pixel presentation, synthesized FM/PSG-like timbres and no borrowed characters, melodies, sprites, maps or branding.

## Player and controls
EKO moves horizontally, jumps, attacks and can take damage. Keyboard controls are arrows/A-D, X (jump), Z (attack), P/Escape (pause), Enter (start). Touch controls expose the same actions. Intended target is 60 updates per second with a fixed 1/60-second simulation step and pixelated scaling.

Movement tuning: horizontal acceleration and friction, capped horizontal velocity, gravity, jump impulse, six-frame coyote window, eight-frame jump buffer. These values are prototype tuning constants, not final balance.

## Worlds
| Stage | Region | Palette mood | Threats | Objective |
|---|---|---|---|---|
| 1 | Verdant Ruins | teal, moss, warm gold | scouts, hoppers | reach the first gate |
| 2 | Neon Foundry | violet, magenta, amber | drones, guards | cross industrial platforms |
| 3 | Abyss Core | deep blue, violet, ice | wraiths, guards, Null Architect | defeat boss and exit |

## Stage layouts and enemy behaviors\nEach region now uses a different platform arrangement and encounter placement. Scouts patrol horizontally; hoppers oscillate vertically; drones and wraiths hover with a bounded vertical path and gently track EKO; guards require two successful hits and briefly recoil/stun. The third stage boss patrols, periodically aims projectiles toward EKO, and must be defeated before the exit can complete the game.\n\n## Combat and progression
- Contact with enemies or boss damages EKO, with a temporary invulnerability window.
- Attack uses a short active window and checks nearby targets.
- Memory shards add score. Enemy defeats and boss damage also add score. Defeating a tougher guard awards more points.
- Three hearts represent health. Zero health triggers Game Over.
- Boss health is shown in a HUD bar; defeating the boss unlocks the final exit.
- Stage transitions award a gate bonus, reset the player position and save a checkpoint at the newly unlocked stage.

## Narrative beats
- Intro/title: a broken signal calls EKO toward the three regions.
- Stage 1: the world is alive but its memory pathways are fragmented.
- Stage 2: the factory has converted memory into hostile machinery.
- Stage 3: the Null Architect protects the final core.
- Ending: the signal returns and the world is restored.

## Accessibility and UX
Keep controls consistent, expose touch targets, avoid relying on color alone for essential state, and provide keyboard alternatives. Reduced-motion mode, remappable controls, captions, and a dedicated accessibility screen are future work and must not be described as implemented.

## Acceptance criteria
- Game starts and can be played from title to ending.
- All three stages are reachable; boss blocks final completion until defeated.
- Pause, restart, score, health, stage display, touch controls and local checkpoint save work.
- No external network or asset dependency.
- Browser console has no uncaught error during a complete playthrough.
- 60 Hz simulation behavior is measured on target devices before performance is claimed.
