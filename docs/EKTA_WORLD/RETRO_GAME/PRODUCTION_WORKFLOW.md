# Production Workflow and Role Prompt
**ID:** EKTA-WORLD-RETRO-WORKFLOW-0001 · **Revision:** 0.2

## Studio roles
The virtual studio combines creative director, game designer, level designer, gameplay engineer, pixel artist, animator, motion designer, chip-tune composer, sound designer, UI designer, QA engineer and release manager. One contributor may cover several roles, but each output still requires a named review gate.

## End-to-end workflow
1. **Brief:** define fantasy, audience, platform, constraints, content boundaries and acceptance criteria.
2. **Concept:** one-page GDD, game loop, player verbs, world map, narrative beats and risk list.
3. **Vertical slice:** implement one complete stage, player controls, collision, one enemy, pickup, HUD and sound feedback.
4. **Content production:** add remaining stages, enemy variants, boss, level pacing and original visual/audio motifs.
5. **UX and packaging:** title, pause, settings, help, touch, keyboard/gamepad, save, game over and ending.
6. **Verification:** syntax, static contract, headless runtime smoke, offline dependency scan, browser smoke, mobile viewport, audio gesture, input, full playthrough and save/restore.
7. **Release:** version, changelog, source hashes, license/provenance record, known limitations and rollback instructions.
8. **Maintenance:** triage defects, reproduce, patch, retest and preserve evidence.

## TEIR loop
**Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate.** A passing static test cannot replace browser gameplay testing.

## Master creation prompt
> Act as a complete independent retro game studio. Create an original 16-bit-inspired game with a 320×224 logical resolution, nearest-neighbor scaling, fixed 60 Hz simulation, responsive platform controls, layered parallax, animated original sprites, impact feedback, synthesized FM/PSG-inspired sound, title and pause flows, settings/help, at least three distinct stages, varied enemies, collectibles, a final boss, score, health, checkpoint persistence, game-over and ending states. Deliver a single self-contained offline HTML file. Never copy commercial game art, characters, music, maps, code or trademarks. Make real decisions without asking for nonessential approval. Do not claim features or tests that are not implemented and evidenced.

## Specialist review prompts
- **Creative director:** challenge whether the core fantasy, visual language and progression are distinct and coherent.
- **Game designer:** inspect game loop, difficulty curve, player verbs, reward economy and failure recovery.
- **Level designer:** validate safe landing zones, readable routes, hazard fairness and stage identity.
- **Gameplay engineer:** audit frame determinism, collision edge cases, input buffering, state transitions and persistence.
- **Pixel artist/animator:** enforce silhouette, palette discipline, readable animation timing and original asset provenance.
- **Audio designer:** review oscillator envelopes, mix headroom, fatigue, user-gesture activation and mute behavior.
- **UI/accessibility:** test touch target size, keyboard access, focus, contrast, status communication and reduced motion.
- **QA:** use a reproducible test matrix, exact build hash, browser/device matrix and severity-ranked defect log.

## v0.2 production record\n- Stage-specific platform and enemy layouts implemented.\n- Enemy behaviors: patrol, hop, hover/chase, two-hit guard, stun/recoil.\n- Null Architect: health bar, patrol, aimed projectile pattern and final exit lock.\n- Stage transition checkpoint ordering corrected to save the newly unlocked stage.\n- Node VM headless smoke test exercises startup, frame scheduling, HUD, LocalStorage checkpoint and continue flow.\n- Real browser and physical-device tests remain separate release gates.\n\n## Required delivery package
Playable source, GDD, architecture, workflow/prompt, encyclopedia, validation scripts, CI workflow, change record, release notes and evidence report.
