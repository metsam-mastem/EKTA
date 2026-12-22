# QA and Release Record
**ID:** EKTA-WORLD-RETRO-QA-0001 · **Candidate:** 0.3.0

## Automated verification matrix
| Check | Method | State |
|---|---|---|
| Single-file/offline/320×224 contract | Python source assertions | Previously PASS; rerun required on v0.3 head |
| JavaScript syntax | Node.js syntax check | Rerun required on v0.3 head |
| Three stages, enemies, boss and input contracts | Python source assertions | Rerun required on v0.3 head |
| Runtime boot/frame/HUD/save/continue | Node VM browser stubs | Rerun required on v0.3 head |
| Platform landing/underside/side/bounds | Node VM test hooks | Added; rerun required on v0.3 head |
| Coyote-time behavior | Node VM test hooks | Added; rerun required on v0.3 head |
| Invalid/unsupported save rejection | Node VM test hooks | Added; rerun required on v0.3 head |
| Stage transient-state reset | Node VM test hooks | Added; rerun required on v0.3 head |
| Gamepad Start start/pause/resume edges | Node VM simulated controller | Added; rerun required on current head |
| Touch pause control and overlay precedence | Static contract check; physical touch NOT RUN | Control added; real-device check pending |
| Procedural EKO walk-cycle contract | Python source assertion | Added; rerun required on current head |
| Full EKTA repository CI | GitHub Actions | Pending for current head |
| Browser title-to-ending playthrough | Chromium/Firefox/WebKit | NOT RUN |
| Mobile touch/audio on real device | Android/iOS browser | NOT RUN |
| Physical gamepad matrix | supported controller/browser combinations | NOT RUN |
| Native Genesis build | SGDK toolchain | Separate workstream |

## v0.3 changes under test
- Axis-separated horizontal/vertical platform collision response.
- Landing from above, collision with platform underside, side blocking and world bounds.
- AABB melee/contact/projectile collision checks.
- Safe handling of missing Gamepad axes/buttons and blur-time input clearing.
- Versioned checkpoint validation, score/health clamping and invalid save rejection.
- Reset of stale jump/combat/invulnerability state on stage transitions.
- Bounded drone/wraith chase and projectile cleanup after boss defeat.
- Automated tests for collision geometry, coyote time, save validation and stage reset.

## Release gates
Do not call this release-ready until current-head CI passes, a real browser smoke test and complete playthrough pass, save/restore is checked in browser, and mobile input/audio are tested. Gamepad compatibility requires controller/browser evidence. Native hardware compatibility requires SGDK build and emulator/hardware evidence.

## Known limitations
- Headless tests do not validate actual Canvas pixels, browser scheduling, Web Audio output, touch ergonomics or physical controllers.
- Checkpoint restores stage-start state only; it does not persist enemy/pickup/boss positions.
- Settings are currently a sound toggle, not a full settings system.
- Reduced-motion, remappable controls and captions are not implemented.
- Browser simulation is Genesis-inspired, not Genesis hardware emulation.
- Fixed 60 Hz simulation is implemented; sustained performance has not been measured on target devices.

## Defect policy
Track severity, exact reproduction, expected/actual result, browser/device, candidate SHA, fix commit and retest evidence. Never close a defect based only on a code edit.
