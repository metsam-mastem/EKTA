# FontLab Completion Matrix

**Rule:** completion is evidence-based. This matrix intentionally distinguishes a documented plan from a working and validated feature.

| Capability | Current maturity | Evidence required for completion |
|---|---|---|
| Product scope and architecture | IMPLEMENTED | Reviewed architecture and handoff docs |
| Repository placement and navigation | IMPLEMENTED | Main README and atlas links |
| Source register and offline policy | IMPLEMENTED | Versioned manifest and policy |
| Local file inventory | IMPLEMENTED; hardening in progress | Unit and CLI tests on supported OS |
| SHA-256 provenance | IMPLEMENTED | Known digest test and report |
| SQLite index | IMPLEMENTED; schema expansion | Round-trip, migration and idempotence tests |
| Font metadata | IMPLEMENTED via optional FontTools | Real licensed fixtures and malformed-file tests |
| Upstream source sync | PLANNED | Pinned sync, checksum and license gates |
| FontForge adapter | PLANNED | Version probe, import/export test and isolated execution |
| fontmake/ufo2ft adapter | PLANNED | Reproducible build fixture |
| HarfBuzz shaping | PLANNED | Script-specific shaping corpus |
| FreeType rasterization | PLANNED | Golden render and cross-platform checks |
| FontBakery QA | PLANNED | Reproducible reports and policy |
| Unicode/bidi integration | PLANNED | ICU/FriBidi test matrix |
| Graphical UI/local API | PLANNED | Offline workflow and accessibility tests |
| Basic AI assistance | PLANNED | Evidence-grounded output and permission checks |
| Offline portable bundle | PLANNED | Clean-machine installation and smoke tests |
| Vazir Next font artifacts | NOT IMPLEMENTED | Glyph source, build, QA, license and release evidence |

## Exit condition

FontLab can be called operationally independent when a contributor can install it from repository instructions, inventory local fonts, inspect provenance, run tests, reproduce outputs, understand all safety constraints and continue work from the roadmap without chat history.

The complete long-term product is not considered finished until all required gates are validated. This is a staged engineering product; no document can substitute for missing engines, UI or test evidence.
