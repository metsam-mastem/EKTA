# EKTA WORLD: The Lost Core — Release Notes

## 0.2.0 — Gameplay Engineering
**Status:** Candidate; exact-head CI passed; awaiting documentation cleanup commit verification and merge.

### Added
- Three stage-specific platform layouts and enemy rosters.
- Scout patrol, hopper bobbing, bounded drone/wraith hover-chase and two-hit guard behavior.
- Enemy stun/recoil feedback.
- Null Architect health increase, health/attack indicators and aimed projectile attacks.
- Headless Node VM runtime smoke harness covering boot, frame loop, HUD, save and Continue.
- Expanded automated contract checks and engineering documentation.

### Fixed
- Flying enemy movement is bounded around a stable base height rather than accumulating vertical drift.
- Stage-gate checkpoint is written after the next stage is loaded, so Continue resumes the newly unlocked stage.

### Verification
- Retro-game focused workflow passed on exact gameplay candidate head: run 51095647583.
- Repository-wide validation passed on exact gameplay candidate head: run 51095647783.
- Repository intelligence assessment passed: run 51095647687.
- Headless smoke is not a real browser rendering or full playthrough.
- Physical mobile, audio and controller tests remain unrun.

### Compatibility
- Same standalone offline HTML file and /retro-game/ EKTA runtime route.
- No external runtime assets or CDN.
- Not a native Sega Mega Drive/Genesis ROM.
