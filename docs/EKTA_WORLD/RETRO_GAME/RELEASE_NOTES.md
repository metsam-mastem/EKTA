# EKTA WORLD: The Lost Core — Release Notes

## 0.3.0 — Physics and Runtime Hardening
**Status:** Candidate; current-head CI pending.

### Added
- Procedural EKO walk-cycle pose changes driven by movement and fixed simulation frames.

### Fixed and hardened
- Replaced landing-only collision handling with axis-separated horizontal and vertical platform resolution.
- Added side blocking, platform underside collision, landing from above and world-edge velocity clamps.
- Replaced approximate enemy/boss/projectile contact checks with AABB hitboxes.
- Reset movement, jump-buffer, coyote, attack and invulnerability timers when loading a stage.
- Bounded drone/wraith chase movement to each enemy's patrol interval.
- Cleared remaining boss projectiles when the boss is defeated.
- Guarded optional Gamepad axes/buttons, added Start-to-start/pause/resume behavior and clear held/buffered input when the window loses focus.
- Added a dedicated touch pause control and layered overlays above gameplay controls.
- Validate LocalStorage checkpoint version and shape; clamp score/health and reject invalid stage/save records.

### Tests added
- Headless tests for landing, underside, side and world-boundary collision.
- Coyote-time acceptance/rejection checks.
- Valid, corrupt and unsupported checkpoint checks.
- Stage transition transient-state reset check.
- Test-only hooks are gated by window.__EKTA_TEST__.

### Verification boundaries
All tests added in this candidate must be rerun against the final candidate SHA. Headless VM checks do not replace browser rendering, full playthrough, physical mobile/audio or controller QA.

## 0.2.0 — Gameplay Engineering
- Stage-specific layouts and enemy rosters; scout, hopper, drone/wraith and guard behavior.
- Null Architect health bar, aimed projectiles and final-exit lock.
- Stage-gate checkpoint ordering fix.
- Initial headless boot/frame/HUD/save/continue smoke test.
- Focused and repository-wide CI passed on the earlier v0.2 candidate head; those results do not certify v0.3.
