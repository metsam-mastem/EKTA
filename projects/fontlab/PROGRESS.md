# FontLab Progress Ledger

**Last updated:** 2026-12-19  
**Work branch:** feature/fontlab-full-stack-2026-12-19-v2  
**Foundation:** PR #316 and PR #317 merged  
**Current work:** Full-stack local-first pipeline; head CI matrix and engine integration passed

| Work item | State | Evidence / next action |
|---|---|---|
| Architecture, data model and handoff | IMPLEMENTED | Versioned docs and structured session archive |
| Local inventory, SHA-256 and SQLite | IMPLEMENTED | CLI, bounded metadata inspection, idempotent upsert |
| Source governance | VALIDATED — CI | 17-source JSON/YAML catalog; strict 40-char commit and HTTPS license evidence validation |
| Immutable upstream pins | PARTIAL | 11/17 pinned; FontForge restricted; 6 remain unpinned |
| Upstream license evidence | PARTIAL | 10 open engine/binding entries with exact evidence; FontForge restricted; corpus licensing remains per-font/family review |
| Fontmake build | VALIDATED — CI | UFO/Designspace, TTF/OTF/variable modes, output SHA-256 and original UFO fixture |
| FontBakery QA | IMPLEMENTED — CI pending | Universal and Google Fonts profile adapter |
| FontForge conversion | IMPLEMENTED — CI pending | Safe argument-array CLI adapter; native executable remains external |
| HarfBuzz shaping | IMPLEMENTED — CI pending | uharfbuzz adapter with direction/script/language and glyph cluster output |
| FreeType rasterization | IMPLEMENTED — CI pending | freetype-py adapter with per-glyph bitmap metadata and SHA-256 |
| Unicode / bidi diagnostics | IMPLEMENTED — CI pending | Codepoint/category/bidi/join-control audit; script hints are explicitly heuristic |
| Safe source acquisition | IMPLEMENTED — CI pending | Explicit GitHub commit archive fetch, mandatory SHA-256, size/member caps and traversal/link refusal |
| Local API / GUI | IMPLEMENTED — CI pending | Read-only loopback HTTP API, workspace boundary checks, offline static workbench |
| Portable offline bundle | IMPLEMENTED — CI pending | Python wheelhouse ZIP, per-wheel hashes, shell and PowerShell installers; native FontForge excluded |
| Test coverage | IMPLEMENTED — CI pending | Core, adapter, archive safety, local server, text audit and bundle tests |
| Vazir Next production artifacts | NOT IMPLEMENTED | Requires identified source, per-font rights review, complete glyph coverage, QA and release evidence |

## CI evidence

Latest head commit: `01a4ade88e93106b7985cd42307d4a80b9aee072`.

- Six-platform CLI matrix (Ubuntu, Windows, macOS; Python 3.11 and 3.12): SUCCESS.
- Engine integration smoke test: SUCCESS, including installation of Fontmake/FontBakery, building an original UFO fixture, inventory metadata verification, and HarfBuzz/FreeType execution against the built font.
- Repository docs/runtime validation: SUCCESS.

Runs: https://github.com/metsam-mastem/EKTA/actions/runs/50440565415 and https://github.com/metsam-mastem/EKTA/actions/runs/50440565378

The earlier CLI syntax and FreeType dependency issues were corrected and the latest head passed all listed jobs.

## Operating boundary

No third-party font corpus was downloaded or redistributed. Source acquisition is implemented but has not been run against the public network in this work session. The source manifest records candidate engines and license evidence; it does not certify every font file. The offline wheel bundle contains Python wheels only and cannot promise a fully native, cross-platform FontForge package.

## Next actions

1. Add rights-cleared multilingual fixtures and extend shaping/rendering regression coverage.
2. Add real multilingual font fixtures with explicit redistribution rights; the current tiny UFO fixture is only a build smoke fixture and does not provide Persian glyph coverage.
3. Validate source fetch against a pinned upstream archive and record its actual digest.
4. Add full script-run segmentation and UAX #9 behavior through maintained shaping/layout engines rather than claiming the heuristic audit is a full bidi engine.
5. Establish the exact Vazir Next source project and rights chain before production build.
6. Run live pinned-source acquisition with recorded digest, then prepare a reviewed release candidate.
