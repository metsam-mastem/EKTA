# EKTA World — Architecture
**Document ID:** EKTA-WORLD-ARCH-0001  
**Status:** IMPLEMENTED — initial additive web slice; broader world remains PARTIAL  
**Date:** 2026-12-11

## Purpose
EKTA World is an optional isometric, pixel-art experience surface over the existing EKTA Runtime. It does not own canonical knowledge, identifiers, taxonomy, graph relations, or workflow execution.

## Preserved boundaries
- Existing FastAPI runtime, AtlasRepository, canonical Git-native records, and current workbench routes remain authoritative.
- World manifest is a static, versioned presentation projection at `runtime/web/world-manifest.json`.
- Frontend assets live beside existing pages under `runtime/web/`.
- New route: `GET /world`; new read-only manifest route: `GET /api/v1/world/manifest`.
- Existing APIs consumed: `/api/v1/overview`, `/api/v1/taxonomy`, `/api/v1/graph`, `/api/v1/search`.
- No write, plugin execution, agent execution, or physical actuation is introduced.

## Frontend composition
- `world.html`: accessible page shell and panel structure.
- `world.css`: responsive layout and visual system.
- `world.js`: canvas renderer, isometric projection, input, selection, missions, API client.
- `world-manifest.json`: map metadata, regions, spawn, connections and presentation-only status.

## Rendering and controls
Canvas renders a tile-based isometric map and procedural pixel-inspired buildings/character. Keyboard: WASD/arrows; E interacts; pointer/touch selects buildings. Zoom controls are bounded. Local mission checkboxes are browser-local progress only and are not canonical achievements.

## API contract
All calls are read-only. Runtime stats come from `GET /api/v1/overview`; the manifest is served as JSON; search uses the existing lexical API. A future adapter may expose concepts/agents/projects as typed world entities, but must reuse existing canonical IDs and permission contracts.

## Security and maturity
Untrusted record content is rendered as escaped text. Search results are escaped before insertion. No HTML from canonical records is executed. Proposed regions are explicitly marked and do not claim operational capabilities. The map is a derived projection, not a second taxonomy.

## Known limitations
The first slice uses procedural geometric sprites rather than an imported sprite atlas; no sound, multiplayer, remote account, agent autonomy, semantic retrieval, or persistent cross-device player state is included. Region routes are bounded to existing pages. Pixel-art visual polish and map expansion are iterative.

## Phase 0.2 — World Intelligence
A read-only `GET /api/v1/world/state` endpoint now projects live metrics from the existing AtlasRepository, graph builder, EID repository, HES Embedded workbench, and UPDS document registry. It does not create a second source of truth. The world UI displays concept/document/territory/graph counts and subsystem health indicators. A degraded UPDS registry is surfaced as degraded instead of blocking the entire world snapshot. The response explicitly declares that canonical writes, agent execution, and physical I/O are not exposed by the world layer.


## Retro Game sibling application — 2026-12-22
The standalone game `apps/ekta-world-retro/index.html` is served at `/retro-game/` through a dedicated static mount in the existing FastAPI runtime. The Knowledge World navigation links to it. This is a separate entertainment application, not an isometric-map mode and not a canonical data editor. Its score/checkpoint data remains browser-local. The game has no API client or write access to EKTA data. See `docs/EKTA_WORLD/RETRO_GAME/README.md` and `INDEX.md` for scope and evidence-aware status.
