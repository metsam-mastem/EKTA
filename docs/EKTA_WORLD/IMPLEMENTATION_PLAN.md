# EKTA World — Implementation Plan
**Document ID:** EKTA-WORLD-PLAN-0001  
**Status:** PROPOSED — follow-on roadmap  
**Initial slice:** 0.1

1. **0.1 Isometric entry surface:** map, player avatar, region selection, keyboard/touch controls, read-only Runtime integration.
2. **0.2 Typed entity adapters:** project/concept/source/agent views using existing canonical IDs, schemas and permission scopes.
3. **0.3 Knowledge navigation:** tree/forest/graph/map/timeline projections with breadcrumbs and stable deep links.
4. **0.4 Asset pipeline:** original pixel-art tilesets, sprite atlas, animation states, attribution and asset license register.
5. **0.5 Guided routes:** research, hardware and software journeys with evidence-aware progress.
6. **0.6 Accessibility and mobile:** reduced-motion mode, keyboard focus, touch navigation, text-first fallback and responsive performance.
7. **0.7 Local-first profile:** optional local persistence with schema/version migration; no cloud account requirement.
8. **0.8 Governed agent presence:** display agent status as read-only events; any execution remains behind existing policy and approval gates.

Acceptance for each phase requires exact-head tests, asset/license review, stable identity, no canonical writes from presentation state, and documented limitations.

## Phase 0.2 — Live World Intelligence (implementation slice)
- [x] Add read-only world state API over existing EKTA subsystem services.
- [x] Render live Atlas, graph, EID, Embedded and UPDS subsystem metrics.
- [x] Expose graph edge count in the world HUD.
- [x] Assert world execution boundaries in API tests.
- [ ] Add periodic refresh with backoff and visible stale-data timestamp.
- [ ] Add deep links from every system indicator to its actual workbench/API view.
- [ ] Add world-local quest definitions sourced from existing project/task registries only when a validated registry is available.


## Retro Game sibling application — 2026-12-22
- [x] Add an independent, single-file offline browser platformer under `apps/ekta-world-retro/`.
- [x] Serve it through the existing Runtime at `/retro-game/` and link it from the Knowledge World navigation.
- [x] Add GDD, architecture, studio prompts/workflow, knowledge atlas, QA record and chat handoff.
- [x] Add static contract tests and a focused GitHub Actions workflow.
- [ ] Complete exact-head CI and browser/device playthrough; do not mark production-ready before evidence exists.
- [ ] Evaluate a native SGDK/68000 port independently; do not conflate browser runtime with Genesis hardware.
