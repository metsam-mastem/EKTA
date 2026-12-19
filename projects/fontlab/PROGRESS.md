# FontLab Progress Ledger

**Last updated:** 2026-12-19  
**Work branch:** feature/fontlab-engine-pipeline-2026-12-19  
**Foundation PR:** https://github.com/metsam-mastem/EKTA/pull/316 (merged)  
**Continuity PR:** https://github.com/metsam-mastem/EKTA/pull/317 (merged)  
**Current work:** Fontmake build and FontBakery QA adapter vertical slice  
**Branch base:** 17ab90f304ec168dcf540bdcd84a262e294c6773

| Work item | State | Evidence / next action |
|---|---|---|
| Architecture, data model and handoff | IMPLEMENTED | Versioned docs and structured session archive |
| Local inventory and SHA-256 | IMPLEMENTED | Single-file/directory intake, symlink avoidance |
| Bounded metadata inspection | IMPLEMENTED | Optional FontTools, size cap and parser errors |
| SQLite index | IMPLEMENTED | Additive metadata fields and upsert |
| Source registry validator | IMPLEMENTED | Schema, IDs, HTTPS, license state/evidence |
| Cross-platform core CI | VALIDATED | 6/6 Ubuntu/Windows/macOS × Python 3.11/3.12 jobs passed on merge commit 2ab4839 |
| Fontmake adapter | IMPLEMENTED — validation pending | Safe subprocess, timeout, output hashing; optional extra; original minimal UFO fixture added |
| FontBakery adapter | IMPLEMENTED — validation pending | Universal / Google Fonts profile runner; optional extra |
| Adapter unit tests | IMPLEMENTED — CI pending | tests/test_engines.py |
| Immutable upstream pins | PARTIAL | 3/15 engines pinned to immutable commits; 12 candidates remain unpinned |
| Upstream engine license evidence | PARTIAL | Exact upstream license files reviewed for fontmake (Apache-2.0), ufo2ft (MIT) and FontBakery (Apache-2.0); 12 entries remain UNREVIEWED |
| Safe source acquisition | PLANNED | Pinned fetch, checksum, safe archive extraction |
| FontForge adapter | PLANNED | Version probe, import/export fixture |
| HarfBuzz shaping | PLANNED | Script-specific glyph and cluster tests |
| FreeType rasterization | PLANNED | Golden render tests |
| Unicode / bidi integration | PLANNED | ICU/FriBidi test matrix |
| Local API / GUI | PLANNED | Offline-first workbench |
| Portable offline bundle | PLANNED | Clean-machine test |
| Vazir Next production artifacts | NOT IMPLEMENTED | Source, build, QA, rights review and release evidence |

## Verification

The merged FontLab workflow run https://github.com/metsam-mastem/EKTA/actions/runs/50430129624 completed successfully: all six OS/Python matrix jobs passed. This validates the pre-adapter core at commit 2ab4839 only.

The new engine adapter code has been committed to this feature branch but has not yet been run by CI. Do not mark the adapter tests or build/QA integrations PASS until the new branch's workflow completes.

No upstream repository or font corpus was downloaded. Three engine revisions are pinned and their exact upstream license files are recorded; this does not approve any font corpus or third-party font for redistribution.

## Next actions

1. Run the new branch CI and fix any failures.
2. Add a minimal, redistributable UFO fixture with explicit license evidence for a real end-to-end build.
3. Add source acquisition with immutable revisions, archive traversal protection and SHA-256 verification.
4. Implement shaping and rasterization adapters with reviewed multilingual fixtures.
5. Add local API/UI after the CLI contracts stabilize.
6. Build Vazir Next only from an identified, rights-reviewed source project.
