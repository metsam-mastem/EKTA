# FontLab Progress Ledger

**Last updated:** 2026-12-19  
**Work branch:** feature/fontlab-full-stack-2026-12-19-v2  
**Current PR:** #330 (draft; not merged)  
**Current work:** Local-first full-stack pipeline; latest branch CI passed

| Work item | State | Evidence / next action |
|---|---|---|
| Architecture, data model and handoff | IMPLEMENTED | Versioned docs and structured session archive |
| Local inventory, SHA-256 and SQLite | IMPLEMENTED | CLI, bounded metadata inspection, idempotent upsert |
| Source governance | VALIDATED — CI | 17-source JSON/YAML catalog; strict 40-char commit and HTTPS license evidence validation |
| Immutable upstream pins | PARTIAL | 11/17 pinned; 6 remain unpinned |
| Upstream license evidence | PARTIAL | 10 open engine/binding entries with exact evidence; FontForge restricted; corpus licensing remains per-font/family review |
| Fontmake build | VALIDATED — CI | UFO/Designspace, TTF/OTF/variable modes, output SHA-256 and original UFO fixture |
| FontBakery QA | VALIDATED — CI | Universal and Google Fonts profile adapter |
| FontForge conversion | VALIDATED — CI | Safe argument-array CLI adapter; native executable remains external |
| HarfBuzz shaping | VALIDATED — CI | uharfbuzz adapter with direction/script/language and glyph cluster output |
| FreeType rasterization | VALIDATED — CI | freetype-py adapter with per-glyph bitmap metadata and SHA-256 |
| Unicode / bidi diagnostics | VALIDATED — CI | Codepoint/category/bidi/join-control audit; script hints are explicitly heuristic |
| Safe source acquisition | VALIDATED — CI; LIVE FETCH NOT RUN | Explicit GitHub commit archive fetch, mandatory SHA-256, size/member caps and traversal/link refusal; live pinned-source digest verification remains pending |
| Local API / GUI | VALIDATED — CI | Read-only loopback HTTP API, workspace boundary checks, offline static workbench |
| Portable offline bundle | VALIDATED — CI | Python wheelhouse ZIP, per-wheel hashes, shell and PowerShell installers; native FontForge excluded |
| Test coverage | VALIDATED — CI | Core, adapter, archive safety, local server, text audit and bundle tests |
| Multiscript production QA | PARTIAL / NOT VALIDATED | Requires licensed fixtures, script coverage, shaping/rendering regressions and expert review |
| Vazir Next production artifacts | NOT IMPLEMENTED | Requires identified source, per-font rights review, complete glyph coverage, QA and release evidence |

## Latest CI evidence

Latest checked branch head: `856c0831761ddaac5a99384ca5c530576656ce80`.

- **EKTA validation** — SUCCESS: https://github.com/metsam-mastem/EKTA/actions/runs/50440980660
  - docs/runtime validation job completed successfully.
- **EKTA FontLab** — SUCCESS: https://github.com/metsam-mastem/EKTA/actions/runs/50440980597
  - Six CLI matrix jobs passed across Ubuntu, Windows and macOS with Python 3.11 and 3.12.
  - Engine integration smoke passed: Fontmake/FontBakery installation, original UFO fixture build, metadata inventory, FontForge command, HarfBuzz and FreeType checks, plus shaping/rasterization against the built fixture.
- Earlier implementation-head runs 50440565415 and 50440565378 also passed.

The prior queued/pending state is resolved: both runs above completed successfully for the previously checked head. Three subsequent documentation-only commits (ending at `0c0844d92a720cccfb967b78c19dadd8dc60ed6b`) were then pushed; no workflow runs are currently associated with that final docs commit, so its CI status is NOT YET VERIFIED. No failing jobs were reported in the two completed runs.

## Operating boundary

No third-party font corpus was downloaded or redistributed. Source acquisition is implemented and CI-tested, but has not yet been run against the public network in this work session. The source manifest records candidate engines and license evidence; it does not certify every font file. The offline wheel bundle contains Python wheels only and cannot promise a fully native, cross-platform FontForge package.

## Next actions

1. Add rights-cleared multilingual fixtures and extend shaping/rendering regression coverage.
2. Add real multilingual font fixtures with explicit redistribution rights; the current tiny UFO fixture is only a build smoke fixture and does not provide Persian glyph coverage.
3. Validate source fetch against a pinned upstream archive and record its actual digest.
4. Add full script-run segmentation and UAX #9 behavior through maintained shaping/layout engines rather than claiming the heuristic audit is a full bidi engine.
5. Establish the exact Vazir Next source project and rights chain before production build.
6. Build a project workspace UI/API with persisted project, build, artifact and QA records; retain allowlisted actions only.
7. Prepare a reviewed release candidate only after live acquisition, clean-machine offline install and multilingual gates pass.
