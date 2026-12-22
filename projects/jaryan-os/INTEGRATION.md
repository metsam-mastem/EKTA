# EKTA Foundation Integration Map
**Status:** PROPOSED — reference-only until adapter contracts and tests exist.

JARYAN OS is a separate product. It may consume selected EKTA foundations through versioned, explicit interfaces. No EKTA subsystem becomes a runtime dependency merely because it is conceptually relevant.

| EKTA foundation | Potential JARYAN OS use | Boundary |
|---|---|---|
| MUA / UMO | Mathematical object identity, coordinate-frame semantics | No assumption of a general computation engine |
| VEL | Typed visual model interchange and graph-like model representation | Not a desktop renderer or plugin runtime |
| VES | Visual engineering workspace patterns and board interactions | Not the whole JARYAN OS shell |
| UMSF | Multidimensional semantic addressing for declared views | Not physical coordinates or an authorization system |
| USDO | Cross-domain descriptive facets | Does not replace EKTA or JOS product taxonomy |
| EKTA taxonomy | Engineering domains, layers and knowledge types | Refer by stable identifiers; do not copy/modify canonical registries |
| EKTA evidence model | Provenance and review discipline | JOS execution evidence requires its own runtime event contract |

## Integration rules
1. Pin source revision and schema version for every adopted interface.
2. Maintain an adapter boundary; do not import EKTA application internals.
3. Preserve source authority and licensing.
4. Record mappings and unsupported semantics explicitly.
5. Validate round trips only where the contract guarantees them.
6. If an adapter is unavailable, JARYAN OS must remain operable without that EKTA subsystem.

## Initial candidate integration sequence
MUA/UMO identity and coordinate-frame references → VEL interchange adapter → EKTA taxonomy/source links → optional VES workspace embedding. Each step requires a dedicated ADR, adapter implementation and contract tests.
