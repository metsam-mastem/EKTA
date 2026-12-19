# FontLab Completion Matrix

**Rule:** maturity is evidence-based. A written plan is not a working feature.

| Capability | Current maturity | Evidence / remaining work |
|---|---|---|
| Product scope, architecture and handoff | IMPLEMENTED | Versioned docs and structured session archive |
| Source catalog and validator | IMPLEMENTED — CI pending after confirmed failure fixes | 17 entries, unique IDs, HTTPS, license state, full commit SHA and HTTPS evidence validation |
| Immutable upstream pinning | PARTIAL | 11/17 entries pinned; 6 remain unpinned |
| License evidence | PARTIAL | 10 open engine/binding entries evidenced; FontForge restricted; font corpora need per-font/family review |
| Local inventory, hashing and metadata | IMPLEMENTED | Single-file/directory intake, bounded FontTools metadata, SHA-256 |
| SQLite index | IMPLEMENTED | Additive schema and idempotent upsert |
| Source acquisition | IMPLEMENTED — CI pending after confirmed failure fixes | Explicit pinned GitHub archive fetch, mandatory checksum, bounded download/unpack and traversal/link protections |
| Fontmake build | IMPLEMENTED — CI pending after confirmed failure fixes | UFO/Designspace compile, TTF/OTF/variable output, provenance and fixture |
| FontBakery QA | IMPLEMENTED — CI pending after confirmed failure fixes | Universal and Google Fonts profiles |
| FontForge conversion | IMPLEMENTED — CI pending after confirmed failure fixes | CLI adapter; native executable external |
| HarfBuzz shaping | IMPLEMENTED — CI pending after confirmed failure fixes | Script/direction/language parameters and glyph cluster output |
| FreeType rasterization | IMPLEMENTED — CI pending after confirmed failure fixes | Glyph bitmap metadata and digest |
| Unicode diagnostics | IMPLEMENTED — CI pending after confirmed failure fixes | Codepoint, combining class, bidi classes, format controls; script hints heuristic only |
| Local API/UI | IMPLEMENTED — CI pending after confirmed failure fixes | Loopback-only read-only API and static UI; workspace path/symlink guard |
| Offline wheel bundle | IMPLEMENTED — CI pending after confirmed failure fixes | Wheelhouse ZIP, checksums and OS-specific installer scripts; native system tools excluded |
| AI-assisted font analysis | PLANNED | Evidence-grounded, optional and permission-limited |
| Multiscript production QA | PARTIAL / NOT VALIDATED | Need licensed fixtures, script coverage, shaping/rendering regressions and expert review |
| Vazir Next production artifacts | NOT IMPLEMENTED | Source identification, rights review, glyph design/build/QA/release |

## Release gates

- **G0 Documentation:** IMPLEMENTED.
- **G1 Core CLI and data layer:** IMPLEMENTED; current branch CI pending after confirmed failure fixes.
- **G2 Source governance and acquisition:** IMPLEMENTED; current branch CI and live digest verification pending.
- **G3 Build/QA engine adapters:** IMPLEMENTED; current branch CI pending after confirmed failure fixes.
- **G4 Multiscript shaping/rendering:** adapters implemented; comprehensive script validation NOT COMPLETE.
- **G5 Local UI/API:** IMPLEMENTED; current branch CI pending after confirmed failure fixes.
- **G6 Portable offline bundle:** IMPLEMENTED for Python wheels; clean-machine and native dependency validation pending.
- **G7 Production release:** NOT COMPLETE.

## Exit condition

FontLab can be called operationally independent only when installation, local inventory, source validation, reproducible tests, source retrieval and recovery instructions work from repository files alone. The broader product is not complete until multilingual QA, rights review and production font artifacts have evidence. Do not equate this implementation milestone with a finished multilingual font editor.
