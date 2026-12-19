# FontLab Completion Matrix

**Rule:** maturity is evidence-based. A written plan is not a working feature.

| Capability | Current maturity | Evidence / remaining work |
|---|---|---|
| Product scope, architecture and handoff | IMPLEMENTED | Versioned docs and structured session archive |
| Source catalog and validator | VALIDATED — CI | 17 entries, unique IDs, HTTPS, license state, full commit SHA and HTTPS evidence validation |
| Immutable upstream pinning | PARTIAL | 11/17 entries pinned; 6 remain unpinned |
| License evidence | PARTIAL | 10 open engine/binding entries evidenced; FontForge restricted; font corpora need per-font/family review |
| Local inventory, hashing and metadata | IMPLEMENTED | Single-file/directory intake, bounded FontTools metadata, SHA-256 |
| SQLite index | IMPLEMENTED | Additive schema and idempotent upsert |
| Source acquisition | VALIDATED — CI | Explicit pinned GitHub archive fetch, mandatory checksum, bounded download/unpack and traversal/link protections |
| Fontmake build | VALIDATED — CI | UFO/Designspace compile, TTF/OTF/variable output, provenance and fixture |
| FontBakery QA | VALIDATED — CI | Universal and Google Fonts profiles |
| FontForge conversion | VALIDATED — CI | CLI adapter; native executable external |
| HarfBuzz shaping | VALIDATED — CI | Script/direction/language parameters and glyph cluster output |
| FreeType rasterization | VALIDATED — CI | Glyph bitmap metadata and digest |
| Unicode diagnostics | VALIDATED — CI | Codepoint, combining class, bidi classes, format controls; script hints heuristic only |
| Local API/UI | VALIDATED — CI | Loopback-only read-only API and static UI; workspace path/symlink guard |
| Offline wheel bundle | VALIDATED — CI | Wheelhouse ZIP, checksums and OS-specific installer scripts; native system tools excluded |
| AI-assisted font analysis | PLANNED | Evidence-grounded, optional and permission-limited |
| Multiscript production QA | PARTIAL / NOT VALIDATED | Need licensed fixtures, script coverage, shaping/rendering regressions and expert review |
| Vazir Next production artifacts | NOT IMPLEMENTED | Source identification, rights review, glyph design/build/QA/release |

## Release gates

- **G0 Documentation:** IMPLEMENTED.
- **G1 Core CLI and data layer:** VALIDATED — current head CI.
- **G2 Source governance and acquisition:** IMPLEMENTED; CI passed, live digest verification pending.
- **G3 Build/QA engine adapters:** IMPLEMENTED; current branch CI pending after confirmed failure fixes.
- **G4 Multiscript shaping/rendering:** adapters validated by integration smoke test; comprehensive script validation NOT COMPLETE.
- **G5 Local UI/API:** IMPLEMENTED; current branch CI pending after confirmed failure fixes.
- **G6 Portable offline bundle:** VALIDATED for wheel bundle generation in CI; clean-machine and native dependency validation pending.
- **G7 Production release:** NOT COMPLETE.

## Exit condition

FontLab can be called operationally independent only when installation, local inventory, source validation, reproducible tests, source retrieval and recovery instructions work from repository files alone. The broader product is not complete until multilingual QA, rights review and production font artifacts have evidence. Do not equate this implementation milestone with a finished multilingual font editor.
