# Repository Atlas Inventory and Consolidation Decisions

**Document ID:** EKTA-AOA-INVENTORY-0001  
**Version:** 0.1.0  
**Review date:** 2026-12-23  
**Authority:** `registry/atlases.json`, `registry/relations.json`, `registry/candidate-atlases.json`  
**Status:** Inventory baseline; full expert content review remains open

## 1. Registry snapshot

| Metric | Current value |
|---|---:|
| Registry records | 30 |
| Active atlas records | 28 |
| Deprecated historical misclassifications | 2 |
| Typed atlas relations | 51 |
| Deprecated historical relations | 2 |
| Candidate atlas records | 9 |
| Candidates with explicit scope resolution | 4 |
| Physical files deleted in this review | 0 |

Registration is a discovery and governance declaration. It does not prove complete content coverage, operational runtime, source freshness or validation.

## 2. Active canonical atlas records

| Atlas ID | Canonical atlas | Entry path |
|---|---|---|
| EKTA-ATL-000001 | EKTA Engineering Knowledge Atlas | `taxonomy/MASTER_TAXONOMY.md` |
| EKTA-ATL-000002 | Universal Knowledge Atlas | `docs/UNIVERSAL_KNOWLEDGE_ATLAS/` |
| EKTA-ATL-000003 | Computational Engineering & Spatial Sciences Atlas | `docs/COMPUTATIONAL_ENGINEERING_ATLAS/` |
| EKTA-ATL-000004 | Electronics Identification & Intelligence | `encyclopedia/electronics/eid/` |
| EKTA-ATL-000005 | Hardware & Embedded Systems Engineering | `docs/HARDWARE_ENGINEERING/` |
| EKTA-ATL-000006 | PAPERFORGE Atlas | `docs/PAPERFORGE_ATLAS/` |
| EKTA-ATL-000009 | EKTA Software Intelligence Atlas | `docs/SOFTWARE_INTELLIGENCE_ATLAS/` |
| EKTA-ATL-000010 | Customer, User & Commerce Operations Atlas | `docs/CONTENT_OPERATIONS/` |
| EKTA-ATL-000011 | Applied Systems Engineering Atlas | `docs/APPLIED_SYSTEMS_ENGINEERING_ATLAS/` |
| EKTA-ATL-000012 | EKTA Poetic Engineering & Cross-Domain Meaning Engine | `docs/POETIC_ENGINEERING/` |
| EKTA-ATL-000013 | AI Systems Engineering Atlas | `docs/AI_SYSTEMS_ENGINEERING_ATLAS/` |
| EKTA-ATL-000014 | Systems, Graphs, Vectors, Signals and Wave Phenomena Atlas | `docs/SYSTEMS_GRAPH_VECTOR_SIGNAL_ATLAS/` |
| EKTA-ATL-000015 | Language Systems Atlas | `docs/LANGUAGE_SYSTEMS_ATLAS/` |
| EKTA-ATL-000016 | Creative Arts and Engineering Atlas | `docs/CREATIVE_ARTS_ATLAS/` |
| EKTA-ATL-000017 | Rust Engineering Atlas | `docs/RUST_ATLAS/` |
| EKTA-ATL-000018 | Typography and Type Engineering Atlas | `docs/TYPE_ATLAS/` |
| EKTA-ATL-000019 | Semiconductor, Processor and Microcontroller Engineering Atlas | `docs/semiconductor-atlas/` |
| EKTA-ATL-000020 | Scientific and Engineering Systems Atlas | `docs/SCIENTIFIC_ENGINEERING_ATLAS/` |
| EKTA-ATL-000021 | Orchestration Engineering Atlas | `docs/ORCHESTRATION_ATLAS/` |
| EKTA-ATL-000022 | Artifact Engineering and Delivery Atlas | `docs/ARTIFACT_ATLAS/` |
| EKTA-ATL-000023 | Ganjoor Knowledge Integration Atlas | `docs/GANJOOR_KNOWLEDGE_ATLAS/` |
| EKTA-ATL-000024 | Neurocognitive and Brain-Body Systems Atlas | `docs/NEUROCOGNITIVE_ATLAS/` |
| EKTA-ATL-000025 | Human Performance, Physical Education, Sport and Nutrition Atlas | `docs/SPORT_MOVEMENT_PERFORMANCE_ATLAS/` |
| EKTA-ATL-000026 | EKTA Application Atlas | `docs/APP_ATLAS/` |
| EKTA-ATL-000027 | RAG Engineering Atlas | `docs/RAG/` |
| EKTA-ATL-000028 | Grand Systems Architecture and Engineering Atlas | `docs/GSA/` |
| EKTA-ATL-000029 | Electronics, Digital Logic and Processor Engineering Atlas | `docs/ELECTRONICS_DIGITAL_PROCESSOR_ATLAS/` |
| EKTA-ATL-000030 | Persian Mathematical Geometry and Proportion Atlas | `docs/PERSIAN_MATHEMATICAL_GEOMETRY_ATLAS/` |
| EKTA-ATL-000029 | Electronics, Digital Logic and Processor Engineering Atlas | `docs/ELECTRONICS_DIGITAL_PROCESSOR_ATLAS/` |
| EKTA-ATL-000030 | Persian Mathematical Geometry and Proportion Atlas | `docs/PERSIAN_MATHEMATICAL_GEOMETRY_ATLAS/` |

## 3. Deprecated registry misclassifications

The Atlas of Atlases architecture defines an atlas as a governed knowledge product/domain collection and distinguishes it from a workspace and an engine. Two historical records violated that boundary.

| Legacy ID | Previous label | Correct classification | Action |
|---|---|---|---|
| EKTA-ATL-000007 | EKTA Studio | User-facing workspace/workbench subsystem | Marked DEPRECATED in atlas registry; canonical subsystem remains `docs/EKTA_STUDIO/` |
| EKTA-ATL-000008 | JARYAN Android Forge | Application factory and Android build subsystem | Marked DEPRECATED in atlas registry; canonical subsystem remains `docs/ANDROID_FORGE/` |

Their historical relation records are also marked DEPRECATED. The IDs and records are retained to preserve traceability; they are not counted as active atlases.

## 4. Embedded or project-scoped atlas documents

These documents contain useful atlas-like knowledge but do not currently have independent identity, lifecycle and ownership sufficient for top-level registration. Keep them within their owning system until the registry supports explicit parent/sub-atlas relationships.

| Document | Classification | Decision |
|---|---|---|
| `docs/HARDWARE_ENGINEERING/HARDWARE_ELECTRONICS_WORKFLOW_ATLAS.md` | Navigation index within HES | Keep under HES; specialist EDPA, EID and Semiconductor authorities are separately indexed |
| `docs/HARDWARE_ENGINEERING/POWER_SUPPLY/03_TOPOLOGY_ATLAS.md` | Power-conversion sub-atlas | Keep under HES/PESA; do not create a second power atlas identity |
| `docs/AI_SYSTEMS_ENGINEERING_ATLAS/12_MEDIA_AND_VISUAL_ATLAS.md` | AI Systems chapter | Keep within AI Systems Engineering Atlas |
| `docs/CREATIVE_ARTS_ATLAS/MATERIALS_TOOLS_AND_WORKSHOP_ATLAS.md` | CAEA sub-atlas | Keep within Creative Arts and Engineering |
| `docs/CREATIVE_ARTS_ATLAS/ARTISTIC_TECHNIQUE_ATLAS.md` | CAEA sub-atlas | Keep within Creative Arts and Engineering |
| `docs/MEDIA_MOTION_FOUNDRY/GAME_RUNTIME_ATLAS.md` | Game-runtime specialization | Keep within Media & Motion Foundry; no second media runtime |
| `docs/EKTA_WORLD/RETRO_GAME/KNOWLEDGE_ATLAS.md` | Project-specific knowledge atlas | Keep under the Retro Game project |
| `docs/SONORA/ENGINE_ATLAS.md` | Product-specific engine capability catalogue | Keep under SONORA; not a universal knowledge atlas |
| `docs/ROBOTICS_MANUFACTURING_FACTORY/KNOWLEDGE_ATLAS.md` | Embedded robotics/manufacturing knowledge package | Keep under RIMF until independent atlas identity and version are defined |
| `docs/AI_FOUNDRY/ACQUISITION_OPERATIONS_ATLAS.md` | Acquisition/operations process catalogue | Keep under AI Foundry operations |
| `docs/REPOSITORY_INTELLIGENCE/GITINGEST_ATLAS.md` | Tool/source dossier | Keep under Repository Intelligence |
| `docs/REPOSITORY_INTELLIGENCE/GITDIAGRAM_ATLAS.md` | Tool/source dossier | Keep under Repository Intelligence |
| `docs/ROADMAP_VENDOR_ECOSYSTEM_ATLAS.md` | Roadmap and research planning document | Do not register as an implemented/canonical atlas |

The current registry schema has no explicit `parent_atlas_id` or `sub_atlas_id` contract. Until that is designed and validated, embedding these records under their existing owner is safer than flattening every chapter into the global atlas registry.

## 5. Candidate resolution and retention

| Candidate | Decision | Current handling |
|---|---|---|
| CAND-002 Typography & Font Technology | Existing Type Atlas is canonical | Candidate retained as provenance with `canonical_atlas_id=EKTA-ATL-000018` |
| CAND-005 Memory & Knowledge Ingestion | Cross-cutting workflow, not a new atlas/store | Compose UCM, RAG, Knowledge Intelligence, source/evidence and AoA |
| CAND-006 Creative Media Production | Knowledge and production are separate owners | CAEA owns knowledge; Media Foundry owns production |
| CAND-009 Universal Materials & Workshop | Not yet proven redundant | Retain pending scope review across HES, PAPERFORGE, RIMF and Invention Factory |
| Other candidates | Unresolved | Preserve until evidence supports promotion, split or rejection |

## 6. Consolidation and pruning rules

1. A title containing the word "atlas" is not sufficient for global registration.
2. A new atlas requires a distinct knowledge scope, owner, canonical path, entry document, version, evidence and explicit relation set.
3. Chapters and project-specific knowledge maps remain under their owning atlas or project unless independent lifecycle requirements justify promotion.
4. Workbenches, factories, registries, engines, provider dossiers and tool catalogues must not be registered as knowledge atlases merely because they contain knowledge.
5. Similarity is not duplication. Keep separate systems when their authority, lifecycle or outputs differ.
6. Prefer explicit crosswalks, deprecation and redirection over deletion.
7. Physical deletion requires proof that the content is redundant, has no unique evidence or dependents, has a canonical successor, and has an approved migration.

## 7. Pruning report

**Conceptual pruning applied:**
- Website Engineering Factory is a UAPGE profile, not a second generator.
- Website Maker is a provider dossier, not an atlas or local runtime.
- Typography candidate is resolved to the existing Type Atlas.
- Memory ingestion candidate is resolved to existing knowledge authorities.
- Creative media candidate is split between CAEA and Media Foundry.
- EKTA Studio and JARYAN Android Forge are removed from the active atlas set by deprecating their historical atlas records.

**Physical files deleted: 0.** All source content, historical IDs, candidate provenance and project-specific knowledge documents are retained.
