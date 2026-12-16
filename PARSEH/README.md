# PARSEH | پارسه

**Independent project workspace — 0.1.0**

PARSEH is a Persian-first, evidence-aware concept atlas and learning environment. It organizes terms, concepts, definitions, distinctions, sources, typed relations, pathways, visual maps, and learning activities into a versioned knowledge system.

## Product thesis
از سرچشمه تا جریان؛ از گره تا شبکه؛ از داده تا معرفت؛ از ایده تا آرتیفکت.

## Scope
- Concept dictionary and multilingual lexicon
- Typed taxonomy and multi-axis classification
- Directed semantic knowledge graph
- Evidence and provenance registry
- Learning system with spaced repetition
- Search, pathways, map/tree/graph exploration
- Local-first web application and portable exports
- Persian RTL, accessible and mobile-first interface

## Repository layout
- `architecture/`: system, domain and integration contracts
- `content/`: taxonomy, editorial and evidence rules
- `data/`: canonical registries and imported candidate datasets
- `governance/`: scope, decisions and change control
- `quality/`: verification plans and acceptance criteria
- `security/`: threat model and permissions
- `source-baseline/lovable/`: exact text-source snapshot recovered from the previous Lovable commit
- `provenance/`: source inventory, checksums and transfer records
- `learning/`: flashcard and review data schemas

## Current baseline
- Prior web application: Lovable project `eb0a16a9-1c5d-44fc-8fb6-826bcde74530`
- Captured source commit: `7622166eef6bdf29aa52bf3fa0650a227fb6b008`
- 101 listed source paths: 99 text files and 2 favicon assets. All 99 text files plus the SVG favicon are preserved under `source-baseline/lovable/`; the ICO binary remains unavailable and is recorded as a transfer gap.
- Separate project documents in Lovable: none listed at capture time.
- Previous candidate lexicon: 159 entries; bridge relations: 110; imported as provisional intake, not yet canonical.
- Learning deck: 20 cards, preserved separately.

## Non-goals
PARSEH is not an EKTA subdomain, does not inherit EKTA runtime contracts, IDs, release cadence or product identity. The hosting repository is only a version-control container. No merge into its default branch is part of this project.

## Status semantics
`PASS` requires recorded evidence. `FAIL` indicates a failed check. `NOT RUN` means no execution evidence. `BLOCKED` means a dependency or access barrier prevents execution. `PROPOSED` is not an implementation claim.

## First entry points
Read `governance/PROJECT_CHARTER.md`, `architecture/SYSTEM_ARCHITECTURE.md`, `architecture/INTEGRATION_BOUNDARY.md`, `content/EDITORIAL_STANDARD.md`, and `provenance/TRANSFER_MANIFEST.md`.
