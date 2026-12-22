# QA and Release Record
**ID:** EKTA-WORLD-RETRO-QA-0001 · **Build:** 0.1.0

## Verification matrix
| Check | Method | State |
|---|---|---|
| Single-file source present | repository path check | IMPLEMENTED |
| External network/CDN references absent | static source scan | NOT RUN in CI yet |
| JavaScript syntax | Node.js `node --check` against extracted script | NOT RUN in CI yet |
| Required UI and stages present | Python static contract test | added; CI result pending |
| Browser title-to-ending playthrough | Chromium/Firefox/WebKit | NOT RUN |
| Mobile touch interaction | physical Android/iOS browser | NOT RUN |
| Audio gesture and mute | physical browser | NOT RUN |
| Save/restore | browser LocalStorage test | NOT RUN |
| Gamepad API | first-controller stick/D-pad/buttons; controller matrix | IMPLEMENTED; DEVICE TEST NOT RUN |
| Authentic Genesis ROM build | SGDK toolchain | OUT OF SCOPE for browser build |

## Release gates
A release candidate requires static tests, browser smoke, a complete playthrough, save/restore verification, no console errors, mobile interaction and source/license review. Hardware compatibility requires a separate SGDK build and emulator/hardware evidence.

## Known v0.1 gaps
- Gamepad API polling is implemented for the first connected controller; controller/device compatibility has NOT RUN.
- Stage checkpoint save and Continue restore are implemented; browser persistence tests have NOT RUN. The checkpoint restores stage, score and health, not exact enemy/pickup/boss positions.
- Browser automation and device tests have not run.
- Reduced-motion, remapping, captions and a richer settings/help UI are not yet present.
- The prototype is not a Genesis ROM and does not model exact VDP/FM/PSG hardware.

## Defect policy
Every defect needs severity, reproduction steps, expected/actual result, browser/device, source commit, fix commit and retest result. Do not close a defect based only on a code edit.
