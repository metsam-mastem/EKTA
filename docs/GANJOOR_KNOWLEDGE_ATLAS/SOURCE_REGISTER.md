# Ganjoor Source Register

**Register status:** RESEARCHED; rights review incomplete.

| Source | Role | Current evidence | Rights / use status |
|---|---|---|---|
| https://github.com/ganjoor/ganjoor-data | Official published poetry JSON export | README, API.md and manifest inspected at immutable commit `0a5a4da0d1b57e635750e869a347506bf093a602`; schema 4; generated 2026-12-13 | Repository metadata has no declared license; bulk redistribution BLOCKED pending written/explicit rights determination |
| https://github.com/ganjoor/GanjoorService | Upstream service and website implementation | Public repository; LICENSE is GPL-3.0; README says production database is not published and public data is exported separately | Software license applies to code, not automatically to corpus data |
| https://api.ganjoor.net/index.html | Current API reference | Swagger UI lists public and authenticated endpoints, SQLite export/import, public-data export and literary analysis | Use public read endpoints only; exclude user/account-linked and administrative data |
| https://ganjoor.net/faq?id=11 | Official access guidance | Points users to ganjoor-data and desktop SQLite release | Access guidance is not itself a data redistribution license |
| https://github.com/ganjoor/desktop/releases/tag/v2.81 | Historical desktop SQLite release | Release includes a 2018 SQLite ZIP asset | Historical snapshot; not a current corpus substitute; rights and freshness need separate review |

## Immutable snapshot evidence

- Upstream repository: `ganjoor/ganjoor-data`.
- Upstream ref: `refs/heads/main` observed at `0a5a4da0d1b57e635750e869a347506bf093a602`.
- Manifest path: `manifest.json`.
- Manifest blob SHA: `b596f20c897742ec84822ad8130f337865102d6b`.
- Manifest schema version: 4.
- Manifest `GeneratedAtUtc`: `2026-12-13T17:20:47.0172879Z`.
- Manifest `PoetsCount`: 248.
- Manifest `PoemsCount`: 140064.
- Manifest `PeopleCount`: 662.
- Manifest `LocationsCount`: 212.
- Manifest `GeoTagsCount`: 264.
- Manifest `PersonTagsCount`: 5726.
- Manifest `LiteraryDevicesCount`: 24.
- Manifest `LiteraryConceptsCount`: 1303.
- Manifest `LiteraryTagsCount`: 3073.

The manifest was fetched and parsed at the pinned commit. Its Git blob SHA is not a SHA-256 of the downloaded file bytes; the acquisition tool must calculate and record the actual SHA-256 after downloading raw bytes. These counts are upstream-declared and manifest-verified, not an EKTA full-corpus acquisition or validation report.

## Rights review requirements

1. Determine the corpus-level license or obtain explicit permission from the data publisher.
2. Determine rights for the underlying poems separately from database selection/arrangement and annotations.
3. Inspect `literary-sources.json` and preserve per-source attribution/license for AcademicCorpus annotations.
4. Record any public-domain, licensed, permission-required or unknown status at work/annotation/artifact level where applicable.
5. Do not infer that the service's GPL-3.0 code license licenses its database.
6. Do not distribute raw corpus snapshots through EKTA Git, Git LFS, release assets or mirrors until redistribution is cleared.
7. Local-only processing is not a blanket legal determination; keep acquisition and use subject to applicable terms.

## Access boundaries

Public export: poets, categories, poems and approved public tags/relations described by upstream. Excluded: comments, bookmarks, reading history, user-account-linked data, edit/correction history and private user information. Do not attempt to acquire excluded material.

## Promotion to canonical EKTA SOURCE

This domain register is a research aid. Before implementation release, promote the upstream project and immutable snapshot into EKTA's canonical SOURCE identity registry using the repository's established ID issuance process. Do not invent a canonical `EKTA-SRC-*` ID in this document.
