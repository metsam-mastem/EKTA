# Production Workflow and Role Prompt
**ID:** EKTA-WORLD-RETRO-WORKFLOW-0001 · **Revision:** 0.3

## Studio roles
Creative director, game designer, level designer, gameplay engineer, pixel artist, animator, motion designer, chiptune composer, sound designer, UI/accessibility designer, QA engineer and release manager. A single contributor may cover multiple roles, but each discipline retains its own review gate.

## End-to-end workflow
1. **Brief:** define fantasy, audience, platform, constraints, content boundaries and acceptance criteria.
2. **Concept:** GDD, game loop, player verbs, world map, narrative beats and risk list.
3. **Vertical slice:** one complete stage, player controls, collision, one enemy, pickup, HUD and sound feedback.
4. **Content:** remaining stages, enemy variants, boss, pacing and original visual/audio motifs.
5. **UX/package:** title, pause, settings/help, touch, keyboard/gamepad, save, game over and ending.
6. **Verification:** syntax, static contract, headless runtime, collision/save unit probes, offline scan, browser smoke, mobile viewport/audio, input matrix, full playthrough and save/restore.
7. **Release:** version, changelog, source hashes, license/provenance, known limits, test evidence and rollback.
8. **Maintenance:** triage, reproduce, patch, retest, preserve evidence and close only verified defects.

## TEIR loop
**Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate.** A passing static or headless test cannot replace real browser gameplay testing.

## Master creation prompt
> Act as a complete independent retro game studio. Create an original 16-bit-inspired platform game with a 320×224 logical resolution, nearest-neighbor scaling, fixed 60 Hz simulation, robust axis-separated platform collisions, coyote time, jump buffering, layered parallax, original animated sprites, impact feedback, synthesized FM/PSG-inspired sound, title/pause/settings/help, at least three distinct stages, varied enemies, collectibles, a final boss, score/health, validated checkpoint persistence, game-over and ending states. Deliver a single self-contained offline HTML file. Never copy commercial game art, characters, music, maps, code or trademarks. Make real decisions without asking for nonessential approval. Do not claim features or tests that are not implemented and evidenced.

## Specialist review prompts
- **Creative director:** challenge whether fantasy, visual language and progression are distinct and coherent.
- **Game designer:** inspect game loop, difficulty curve, player verbs, reward economy and failure recovery.
- **Level designer:** validate safe landing zones, readable routes, hazard fairness and stage identity.
- **Gameplay engineer:** audit deterministic update behavior, collision edges, input buffering, state transitions and persistence.
- **Pixel artist/animator:** enforce silhouette, palette discipline, readable animation timing and original asset provenance.
- **Audio designer:** review oscillator envelopes, mix headroom, fatigue, user-gesture activation and mute behavior.
- **UI/accessibility:** test touch target size, keyboard access, focus, contrast, status communication and reduced motion.
- **QA:** use reproducible tests, exact build hash, browser/device matrix and severity-ranked defect log.

## v0.3 production record
- Axis-separated horizontal/vertical platform resolution, underside and side collision, landing and world-edge clamps.
- AABB melee, enemy, boss and projectile collision checks.
- Stage transient reset, bounded hover/chase, boss projectile cleanup, blur input cleanup and guarded Gamepad property access.
- Versioned checkpoint validation and headless tests for collision, coyote time, save rejection and stage reset.
- Exact-head CI and real-browser/device QA remain release gates.

## Required delivery package
Playable source, GDD, architecture, workflow/prompt, knowledge atlas, validation scripts, CI workflow, change record, release notes and evidence report.
