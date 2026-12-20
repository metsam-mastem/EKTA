# EKTA Application Atlas (EAA)

[راهنمای فارسی](README.fa.md)

**Status:** source intake and candidate-ledger construction in progress  
**Ingestion date:** 2026-12-20  
**Canonical home:** `docs/APP_ATLAS/`  
**Primary source:** user-supplied `apssss.zip`, containing four full-resolution, vertically stitched Android app-drawer screenshots.

## Purpose

Build a complete, evidence-traceable inventory of the applications visible in the supplied screenshots. Each visible label/icon must be recorded before identity resolution. Each resolved application must have a separate technical dossier, official sources, repository/resource mapping, and an EKTA integration assessment.

The atlas is not a list of installed apps inferred from account data. It records only what is visible in the supplied image evidence.

## Source set and ordering

| Source ID | File | Dimensions | Supplied order | Inferred alphabetical sequence |
|---|---|---:|---:|---:|
| APP-SRC-001 | `screen_1.jpg` | 1220 × 16285 | 1 | 4 — R–Z and numeric tail |
| APP-SRC-002 | `screen_2.jpg` | 1220 × 22114 | 2 | 3 — L–R |
| APP-SRC-003 | `screen_3.jpg` | 1220 × 21942 | 3 | 2 — C–L |
| APP-SRC-004 | `screen_4.jpg` | 1220 × 22051 | 4 | 1 — A–C and Persian/system labels |

The filenames preserve the order supplied by the user. The visible alphabetical progression indicates the likely reading order is **screen_4 → screen_3 → screen_2 → screen_1**. This inferred order is a navigation aid, not a change to source provenance. Boundary overlaps and repeated app labels must be checked before deduplication.

## Current extraction snapshot

- **832 candidate observations** and **924 candidate icon slots** are stored in `catalog/candidate-observations.jsonl`.
- Counts by supplied source: screen 1 = 172; screen 2 = 211; screen 3 = 202; screen 4 = 247.
- These are observation rows, not 832 confirmed unique applications. Repeated labels, OCR errors, clipped labels, folder shortcuts and duplicate icons are intentionally retained.
- Screenshot 4 has readable Persian and English labels throughout the visible A–C region; the first OCR-only assessment that called it icon-only was incorrect and has been superseded.
- The coordinate slot ledger contains 924 projection-based candidates. The 92-slot difference from the label register is a review queue, not a confirmed missing-app count. Every crop and row still requires visual confirmation.

## Evidence states

- `OCR_CANDIDATE`: text extracted by OCR or initial visual transcription; not yet confirmed against a crop.
- `VISUALLY_CONFIRMED`: exact label checked against the original screenshot crop.
- `IDENTITY_MATCHED`: exact product identity matched to authoritative developer/store evidence.
- `RESEARCHED`: core technical dossier populated with claim-level sources.
- `TECHNICALLY_REVIEWED`: repositories, license, APIs, offline behavior and risks assessed.
- `VERIFIED`: record passed the complete QA gates. This does not imply the app was installed or tested.
- Exception states: `AMBIGUOUS`, `NOT_FOUND`, `DISCONTINUED`, `DUPLICATE_CONFIRMED`, `OUT_OF_SCOPE`.

## Multi-label taxonomy

1. AI assistants, agents and model clients
2. AI development, inference and local model tooling
3. Software engineering, IDEs, compilers and coding
4. Git, source hosting and DevOps
5. API, backend, cloud and deployment
6. Data, databases, SQL and knowledge management
7. Automation, orchestration and workflow
8. Image, graphic design, illustration and 3D
9. Video, animation and motion design
10. Audio, music and voice
11. Capture, scanning, OCR and document processing
12. File management, storage, backup and transfer
13. Browser, search, networking, VPN and communications
14. Security, privacy and authentication
15. Productivity, office, notes and collaboration
16. Education, learning and research
17. Maps, navigation and geospatial tools
18. Device utilities, accessibility and system tools
19. Finance, commerce and local services
20. Games and entertainment
21. Other / unresolved

## Core record rules

The atlas separates screenshot observations, canonical app identities, evidence claims and repository resources. Names alone are never used as identity keys. Android package ID is preferred; otherwise use a stable official product URL plus publisher.

Every feature, price, offline claim, API claim, license statement and repository association must have its own evidence record. A GitHub search result or Hugging Face name match is not proof of official ownership.

## Current limitations

1. Source ZIP/JPEG binaries are hashed but not yet stored as verified binary assets in GitHub.
2. The 832 observation rows still need coordinate-level crop linkage and visual confirmation.
3. Identity resolution and publisher/package matching remain incomplete.
4. App-by-app feature, pricing, privacy, offline, API and license research remains incomplete except for the first seed records.
5. GitHub/Hugging Face resource mapping must be done after exact identity resolution.
6. No full coverage claim is made until the visible icon count and observation ledger reconcile.

## Consolidated mobile AI ecosystem references

The former `AI_SYSTEMS_ENGINEERING_ATLAS` documentation set has been consolidated here under [`AI_SYSTEMS_REFERENCE/`](AI_SYSTEMS_REFERENCE/). The migration preserves its app audit, technical reference documents, source register and machine-readable component catalog. This is a documentation consolidation only: proposed architectures and untested capabilities remain proposed/not run.

- [Consolidation index](AI_SYSTEMS_REFERENCE/README.md)
- [Mobile AI app ecosystem audit](AI_SYSTEMS_REFERENCE/14_MOBILE_AI_APP_ECOSYSTEM_AUDIT_2026-12-19.md)
- [Source register](AI_SYSTEMS_REFERENCE/SOURCE_REGISTER.csv)
- [Component catalog](AI_SYSTEMS_REFERENCE/system-catalog.json)

## Navigation

- [Source extraction register](SOURCE_EXTRACTION_REGISTER.md)
- [Source evidence manifest](SOURCE_EVIDENCE_MANIFEST.md)
- [Provisional category index](PROVISIONAL_CATEGORY_INDEX.md)
- [Research protocol](RESEARCH_PROTOCOL.md)
- [Source acquisition and storage](SOURCE_ACQUISITION_AND_STORAGE.md)
- [Data model and glossary](DATA_MODEL_AND_GLOSSARY.md)
- [Research backlog](RESEARCH_BACKLOG.md)
- [Candidate observation ledger](catalog/candidate-observations.jsonl)
- [Human-readable candidate label export (CSV)](catalog/candidate-labels.csv)
- [Icon slot coordinate ledger](catalog/icon-slots.jsonl)
- [Icon slot audit](ICON_SLOT_AUDIT.md)
- [Application identities](catalog/applications.jsonl)
- [Claim-level evidence](catalog/evidence.jsonl)
- [Repository resource map](catalog/repository-resources.jsonl)
- [Category taxonomy](catalog/categories.json)
- [Verified source map](RESOURCE_MAP.md)
- [Screenshot sequence and overlap](SOURCE_SEQUENCE_AND_OVERLAP.md)
- [Duplicate and ambiguity register](DUPLICATE_AND_AMBIGUITY_REGISTER.md)
- [Researched seed applications](RESEARCHED_SEED_APPLICATIONS.md)
- [Catalog validation script](../../scripts/app_atlas/validate_catalog.py)
- [Application identity schema](../../schemas/app-atlas-record.schema.json)
- [Observation schema](../../schemas/app-atlas-observation.schema.json)
- [Evidence schema](../../schemas/app-atlas-evidence.schema.json)
- [Repository resource schema](../../schemas/app-atlas-repository-resource.schema.json)
- [Icon slot schema](../../schemas/app-atlas-icon-slot.schema.json)
- [Coverage and QA snapshot](reports/coverage-report.md)
