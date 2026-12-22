# QA and Release Record
**ID:** EKTA-WORLD-RETRO-QA-0001 · **Build:** 0.2.0

## Verification matrix
| Check | Method | State |
|---|---|---|
| Single-file source and 320×224 logical canvas | static contract test | PASS (v0.1 baseline) |
| External network/CDN references absent | static source contract test | PASS (v0.1 baseline) |
| JavaScript syntax | Node.js `node --check` | PASS — exact v0.2 head |
| Required UI, three stages and boss | Python contract assertions | PASS — exact v0.2 head |
| Stage-specific layouts and enemy behaviors | Python source contract assertions | PASS — exact v0.2 head |
| Headless boot/frame/HUD/save/continue smoke | Node VM browser API stubs | PASS — exact v0.2 head |
| Repository-wide validation | EKTA validation workflow | PASS — run 51095647783 |
| Retro-game focused workflow | EKTA World Retro Game workflow | PASS — run 51095647583 |
| Repository intelligence assessment | EKTA Repository Intelligence Assessment | PASS — run 51095647687 |
| Browser title-to-ending playthrough | Chromium/Firefox/WebKit | NOT RUN |
| Mobile touch and audio | physical Android/iOS browser | NOT RUN |
| Physical gamepad matrix | supported controller/browser combinations | NOT RUN |
| Authentic Genesis ROM build | SGDK toolchain | OUT OF SCOPE for browser build |

## v0.2 implementation evidence
- Three different platform layouts and stage-specific enemy rosters are defined in source.
- Enemy types include horizontal patrol, vertical hop, bounded hover/chase and two-hit guard behavior.
- The Null Architect has a health bar, patrol movement and aimed projectile attacks.
- Defeating the boss is required before the final exit can complete the game.
- Stage transition now loads the newly unlocked stage before writing the checkpoint.
- A Node VM smoke harness stubs browser APIs and exercises game startup, scheduled frames, HUD updates, LocalStorage save and Continue.

## Release gates
A release candidate requires static tests, browser smoke, a complete playthrough, save/restore verification, no console errors, mobile interaction and source/license review. Hardware compatibility requires a separate SGDK build and emulator/hardware evidence.

## Known gaps
- Headless tests do not verify real Canvas rendering, browser event timing, audio output, touch ergonomics or gamepad hardware.
- Checkpoint data restores stage, score and health at the start of a stage, not exact enemy/pickup/boss positions.
- Reduced-motion, remappable controls, captions and a richer settings/help UI are not yet present.
- The prototype is not a Genesis ROM and does not model exact VDP/FM/PSG hardware.
- The simulation uses a fixed update step, but sustained 60 FPS performance has not been measured on target devices.

## Defect policy
Every defect needs severity, reproduction steps, expected/actual result, browser/device, source commit, fix commit and retest result. Do not close a defect based only on a code edit.
