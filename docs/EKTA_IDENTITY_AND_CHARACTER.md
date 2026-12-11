# EKTA Identity & Character System

**Status:** PROPOSED identity specification; initial static mascot asset is included.

## Product identity
EKTA remains Engineering Knowledge & Techniques Atlas: an evidence-oriented engineering knowledge operating environment. The character is an interface layer, not a replacement brand or source of truth.

**KAI — Knowledge Atlas Interface** is the proposed companion character. KAI helps people discover knowledge, inspect relationships, understand project state, and request bounded assistance.

Tagline: **کشف کن. بفهم. پیوند بده. بساز. اعتبارسنجی کن.**

## Character concept
KAI is a compact modular explorer: part engineer, part cartographer, part careful maker. A geometric head and single lens represent focus; a compass/tool motif represents navigation and making. It should work as a pixel sprite, SVG icon, isometric avatar, loading companion, and status indicator. KAI is fictional; the product must not claim consciousness, feelings, or guaranteed correctness.

## Visual system

| Token | Value | Use |
|---|---|---|
| Carbon | #111318 | dark surfaces |
| Paper | #F4F2ED | light surfaces |
| Signal red | #C9343D | action/focus accent |
| Muted steel | #77818B | secondary structure |
| Signal green | #9CCB78 | optional status accent |

Pixel-art is the character language; industrial geometry keeps it credible in engineering contexts. Maintain legibility at 16, 24, 32 and 64 px. The SVG is an initial placeholder, not a finished animation or trademark approval.

## Behavior states
- Idle / Explore: neutral and ready to navigate.
- Thinking: retrieval or planning; not a claim of certainty.
- Researching: source collection and evidence count.
- Building: staged proposal or authorized job.
- Review: checks, risks, missing evidence.
- Success: only after a verifiable result.
- Blocked: explain missing permission or dependency.
- Offline: show local-only and stale/remote-unavailable state.

## Interaction principles
1. KAI is a guide, never a gatekeeper; core functions remain usable without it.
2. Every agent action exposes intent, scope, capability, approval and outcome.
3. Distinguish canonical records from indexes, drafts, generated output and history.
4. Use Persian-first RTL while rendering IDs, paths and code LTR.
5. Support keyboard use, focus visibility, screen readers, contrast and reduced motion.
6. Never communicate status through animation alone.

## Asset governance
Persona tokens live in config/ekta-persona.yml. Keep original assets and record provenance/license for external assets. Preserve superseded assets and decisions with dated mappings.

## KAI in EKTA World
The KAI companion panel is integrated into the existing `runtime/web/world.html` and `world.js` experience. It exposes the current selected region, contextual guidance, visible state labels, and live lexical search through `GET /api/v1/search`. The KAI SVG is reused as the avatar; subtle motion is disabled when the operating system requests reduced motion.

Implemented states in this prototype: idle, thinking, researching, guide and blocked. Building, review, success and persistent agent-job states are reserved for a future orchestrator integration and must not be presented as live execution until backed by runtime evidence.

## Maturity
Name/persona and visual tokens: PROPOSED. SVG: IMPLEMENTED initial placeholder. Companion page: IMPLEMENTED prototype. KAI World panel and live search: IMPLEMENTED prototype. Sprite animation beyond subtle CSS float, legal clearance, accessibility audit, browser/device validation and end-to-end API verification: NOT RUN.
