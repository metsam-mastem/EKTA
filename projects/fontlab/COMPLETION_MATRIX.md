# FontLab Completion Matrix

**Rule:** maturity is evidence-based. A written plan is not a working feature.

| Capability | Current maturity | Evidence / remaining work |
|---|---|---|
| Product scope, architecture and handoff | IMPLEMENTED | Versioned documents and session archive |
| Repository placement and navigation | IMPLEMENTED | Main README and atlas links |
| Source catalog | IMPLEMENTED | YAML human-readable catalog and JSON machine-readable registry |
| Source registry validation | IMPLEMENTED | CLI validates schema essentials, duplicate IDs, HTTPS, license state and evidence |
| Immutable upstream pinning | PARTIAL | fontmake, ufo2ft and FontBakery pinned to exact commits; 12 candidates remain unpinned |
| Upstream engine license evidence | PARTIAL | Three exact upstream license files recorded; 12 catalog entries remain UNREVIEWED |
| Local file inventory | IMPLEMENTED | Single file/directory, extension filter, symlink avoidance |
| SHA-256 provenance | IMPLEMENTED | Streaming hash and automated test defined |
| Bounded metadata inspection | IMPLEMENTED | Optional FontTools, file-size cap, malformed-file handling |
| SQLite index | IMPLEMENTED | Additive columns and idempotent upsert |
| Source acquisition/sync | PLANNED | Explicit pinned fetch, archive safety and checksum verification |
| Fontmake build adapter | IMPLEMENTED — validation pending | UFO/Designspace compiler invocation, timeout, output hashes and original minimal UFO fixture |
| FontBakery QA adapter | IMPLEMENTED — validation pending | Universal / Google Fonts profiles, timeout and captured logs; CI installation smoke test |
| FontForge adapter | PLANNED | Version probe, import/export fixture and isolated execution |

| HarfBuzz shaping | PLANNED | Script-specific expected glyph/cluster tests |
| FreeType rasterization | PLANNED | Golden render tests |
| FontBakery QA | PLANNED | Reproducible reports and policy |
| Unicode/bidi integration | PLANNED | ICU/FriBidi test matrix |
| Local API / graphical UI | PLANNED | Offline workflow and accessibility tests |
| Basic AI assistance | PLANNED | Evidence-grounded, optional, permission-limited |
| Portable offline bundle | PLANNED | Clean-machine installation and smoke tests |
| Vazir Next production artifacts | NOT IMPLEMENTED | Glyph source, build, QA, rights review and release evidence |

## Release gates

- **G0 Documentation:** complete.
- **G1 Core CLI:** code implemented; automated execution evidence pending.
- **G2 Source governance:** validator implemented; upstream pinning and license review pending.
- **G3 Engine adapters:** partial implementation; Fontmake and FontBakery adapters await CI and real-font integration evidence.
- **G4 Multiscript QA:** not complete.
- **G5 Local UI/API:** not complete.
- **G6 Portable offline bundle:** not complete.
- **G7 Production release:** not complete.

## Exit condition

FontLab can be called operationally independent only when installation, local inventory, source validation, reproducible tests and recovery instructions work from repository files alone. The broader product is not complete until all required gates have evidence. Do not equate this foundation with a finished multilingual font editor.
