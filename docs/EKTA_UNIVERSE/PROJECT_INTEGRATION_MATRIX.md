# EKTA Universe — Project Integration Matrix

**Version:** 0.1.0  
**Status:** Initial owner-scoped inventory and integration boundaries  
**Source of truth:** each project's own canonical repository

## Integration rule

EKTA is the shared engineering knowledge and coordination layer. It does not automatically absorb the source code, databases, content, assets, product identity or release lifecycle of every project. Independently governed projects remain independent. EKTA integrates them through repository references, manifests, typed crosswalks, versioned APIs and evidence records.

A Git submodule or vendored source import requires a separate license, provenance, dependency, security and update-policy review. A repository search result or README is not permission to redistribute its contents.

## Confirmed repositories

| Project | Canonical repository | Verified role | EKTA integration state | Boundary |
|---|---|---|---|---|
| EKTA | https://github.com/metsam-mastem/EKTA | Engineering knowledge and coordination core | Canonical | Owns shared engineering knowledge and evidence |
| SAEQE | https://github.com/metsam-mastem/SAEQE | Human–AI growth and continuity platform | Source reference recorded | Separate platform, runtime, memory and roadmap |
| Atomic-Z-Customi-Z | https://github.com/metsam-mastem/Atomic-Z-Customi-Z | Android-first Godot vehicle customization workbench | Source reference recorded | Separate app runtime, BuildDocument and assets |
| CORE-ON | https://github.com/metsam-mastem/CORE-ON | Quran knowledge and integrity platform | Source reference recorded | Separate content, rights and scholarly governance |
| 3DCAP | https://github.com/metsam-mastem/3DCAP | Guided 3D capture project | Existing source pointer documented | License unresolved; reference only |
| GTC | https://github.com/metsam-mastem/GTC | Gadget Time Capsule | Existing pinned submodule documented | Separate repository and lifecycle |

## Known project concepts not found as owner-scoped repositories

The following names are retained as project concepts from the existing project context. An owner-scoped GitHub repository search did not return a matching repository for these names; this does not prove that no private, renamed or not-yet-created repository exists.

| Project concept | Intended role | Repository status | EKTA handling |
|---|---|---|---|
| CODEXVERSE | Universal book, archive and research platform | No matching owner-scoped repository found | Concept reference only; no source imported |
| GITVERSE | Visual Git workbench | No matching owner-scoped repository found | Concept reference only; no source imported |
| MOTORFORGE | Realistic vehicle simulation and commercial platform | No matching owner-scoped repository found | Concept reference only; no source imported |

## Internal EKTA/JARYAN subsystems

These are tracked inside EKTA or as modules already documented by EKTA; they must not be duplicated as external repositories without an explicit boundary decision:

- EKTA Studio and Plugin Orchestration.
- JARYAN Termux Bridge / Bridge X.
- JARYAN Android Forge.
- JARYAN Intelligent Browser Runtime.
- HES and its specialist engineering domains.

## Integration maturity

- `CONCEPT_REFERENCE`: project identity is known, but no matching repository has been verified.
- `SOURCE_REFERENCE`: canonical repository and high-level role are verified; no code import or runtime integration is implied.
- `CONTRACT_LINKED`: versioned API/schema or data contract is reviewed.
- `ADAPTER_VALIDATED`: a bounded adapter passes contract and scenario tests.
- `FEDERATED_OPERATIONAL`: independently governed systems exchange approved data/events with audit evidence.

No project in this matrix is marked `ADAPTER_VALIDATED` or `FEDERATED_OPERATIONAL` by this initial pass.

## Next integration sequence

1. Complete root license, dependency and source-history audits for confirmed repositories.
2. Record project manifests and exact revisions.
3. Select non-invasive shared contracts and stable cross-project identifiers.
4. Build read-only adapters before write-capable integrations.
5. Validate each adapter independently and attach evidence.
6. Only then consider submodule pins or additional source transfer.
