# EKTA Atlas of Atlases (AoA)
## اطلسِ اطلس‌ها — فهرست مادر و سامانه فدره‌سازی اطلس‌ها

**Version:** 0.1.0  
**Status:** IMPLEMENTATION FOUNDATION  
**Parent:** Universal Knowledge Atlas (UKA)

## Purpose

The Atlas of Atlases is EKTA's top-level navigation and governance layer for specialist atlases, encyclopedias, technical libraries, research collections, workbenches and domain knowledge systems.

It answers:
- What knowledge atlases exist or are planned?
- What is each atlas responsible for, and what is explicitly outside its scope?
- Where is its canonical content, taxonomy, schema, source register, tests and interface?
- What is its implementation and evidence maturity?
- Which other atlases does it depend on, overlap with, or exchange records with?
- What remains unresearched, unimplemented, unverified or blocked?

The AoA is a **catalogue and federation layer**, not a replacement encyclopedia and not a second copy of specialist content.

## Core rules

1. **One canonical home:** each specialist atlas owns its detailed records. AoA stores metadata, links, contracts and status.
2. **UKA is the universal knowledge navigation layer:** specialist atlases map to UKA fields through explicit crosswalks.
3. **EKTA governance remains authoritative:** existing IDs, taxonomies, predicates, schemas and project boundaries are preserved.
4. **No false completion:** requested, proposed, researched, documented, implemented and validated are distinct statuses.
5. **Evidence before promotion:** AI-generated or conversation-derived entries are candidates until reviewed against repository artifacts and sources.
6. **Federated, not duplicated:** integrations use stable atlas IDs, record IDs, typed relations, versioned schemas and provenance.
7. **Offline-first:** registries and navigation must work from local files; network integrations are optional adapters.
8. **Many-to-many classification:** an atlas can map to several UKA fields and connect to multiple sibling atlases.
9. **No forced hierarchy:** relationships such as overlaps, depends-on and contributes-to are explicit graph edges, not implied by folder nesting.
10. **Preserve history:** retirement and replacement never recycle IDs or erase prior versions.

## Architecture

```text
EKTA
└── Atlas of Atlases (AoA)
    ├── Atlas Registry + JSON Schema
    ├── Atlas Relationship Graph
    ├── UKA Field Crosswalk
    ├── Maturity / Evidence / Coverage Index
    ├── Source & Provenance Index
    └── Navigation API / Explorer (future runtime)
         ├── Universal Knowledge Atlas
         ├── Engineering Atlas / EKTA Core
         ├── Computational Engineering & Spatial Sciences (CESA)
         ├── Electronics Identification & Intelligence (EID)
         ├── Hardware Engineering (HES)
         ├── PAPERFORGE
         ├── EKTA Studio / Android Forge
         └── specialist and emerging atlases
```

## Repository layout

- `registry/atlases.json` — canonical machine-readable atlas registry.
- `registry/atlas.schema.json` — validation contract for atlas records.
- `registry/relations.json` — typed links between atlas identities.
- `registry/candidate-atlases.json` — requested or proposed atlases not yet verified as repository implementations.
- `docs/ARCHITECTURE.md` — architecture and federation rules.
- `docs/INTEGRATION_CONTRACT.md` — requirements for adding or connecting an atlas.
- `docs/ROADMAP.md` — staged delivery and acceptance gates.

## Status vocabulary

| Status | Meaning |
|---|---|
| `REQUESTED` | Requested in project conversations; no repository implementation implied |
| `PROPOSED` | Architecture or scope proposed |
| `DOCUMENTED` | Relevant repository documentation exists |
| `RESEARCHED` | Research artifacts and sources exist; review may still be pending |
| `IMPLEMENTED` | A working implementation exists in a stated scope |
| `VALIDATED` | Explicit acceptance tests passed and evidence is recorded |
| `BLOCKED` | Work cannot proceed; blocker is recorded |
| `DEPRECATED` | Retained for history but no longer active |
| `UNKNOWN` | Evidence is insufficient to classify |

An atlas can have separate maturity values for content, software/runtime, data, and validation. Never compress them into one completion percentage.

## Registered atlas: ASEA

The [Applied Systems Engineering Atlas](../APPLIED_SYSTEMS_ENGINEERING_ATLAS/README.md) is registered as EKTA-ATL-000011. It owns applied system-case modeling, architecture selection, lifecycle and evidence-oriented composition methods. It references rather than duplicates specialist-domain content.

## Registered atlas: Poetic Engineering

The [Poetic Engineering Atlas](../POETIC_ENGINEERING/README.md) is registered as EKTA-ATL-000012. It provides creator-aware, evidence-first mappings between canonical engineering knowledge and literary/artistic works; it reuses rather than duplicates the concept graph and source corpus.

## How to add an atlas

1. Check for an existing atlas before creating a new identity.
2. Assign a permanent `atlas_id` and canonical repository path.
3. Define mission, scope, exclusions, owner, language and version.
4. Add explicit UKA field mappings and sibling relations.
5. Declare schemas, identifiers, sources, tests and interfaces.
6. Record maturity with evidence references.
7. Validate the registry and request review before promotion.

## Current implementation boundary

This commit establishes the registry contract, initial catalogue and federation documentation. It does **not** claim that a visual explorer, graph database, semantic search, automated coverage engine or every listed specialist atlas is already implemented. Those are subsequent runtime milestones.

## Federation inventory expansion — 2026-12-23

The canonical registry now contains 30 records: 28 active knowledge atlases and 2 deprecated historical misclassifications (workspace/factory entries). Since the original 12 records, 18 specialist atlas entry documents and 36 new evidence-linked relations were added, bringing the relation total to 51 (including 2 deprecated historical edges). Registration remains metadata-only: it does not assert complete corpus coverage, an operational runtime or validation.

Newly registered specialist atlases:
- AI Systems Engineering Atlas
- Systems, Graphs, Vectors, Signals and Wave Phenomena Atlas
- Language Systems Atlas
- Creative Arts and Engineering Atlas
- Rust Engineering Atlas
- Typography and Type Engineering Atlas
- Semiconductor, Processor and Microcontroller Engineering Atlas
- Scientific and Engineering Systems Atlas
- Orchestration Engineering Atlas
- Artifact Engineering and Delivery Atlas
- Ganjoor Knowledge Integration Atlas
- Neurocognitive and Brain-Body Systems Atlas
- Human Performance, Physical Education, Sport and Nutrition Atlas
- EKTA Application Atlas
- RAG Engineering Atlas
- Grand Systems Architecture and Engineering Atlas
- Electronics, Digital Logic and Processor Engineering Atlas
- Persian Mathematical Geometry and Proportion Atlas

All entries retain separate content, runtime, evidence and validation maturity dimensions. Each active atlas now carries required `routing_tags` for machine selection; these are retrieval hints, not a replacement for the Universal Knowledge Atlas taxonomy. Website briefs may provide optional `topic_tags` to guide read-only selection. The candidate backlog is preserved; resolved overlaps carry explicit resolution references rather than being silently deleted.

- [Repository Atlas Inventory and Consolidation Decisions](REPOSITORY_ATLAS_INVENTORY.md): active atlas set, embedded atlas documents, deprecated classifications and pruning policy.

## Entry points

- [Registry](../../registry/atlases.json)
- [Candidate backlog](../../registry/candidate-atlases.json)
- [Relationships](../../registry/relations.json)
- [Architecture](ARCHITECTURE.md)
- [Integration contract](INTEGRATION_CONTRACT.md)
- [Roadmap](ROADMAP.md)
- [Universal Knowledge Atlas](../UNIVERSAL_KNOWLEDGE_ATLAS/README.md)
