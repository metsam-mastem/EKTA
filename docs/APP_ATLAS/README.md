# EKTA Application Atlas (EAA)

**Status:** source intake and candidate extraction in progress  
**Source set:** user-supplied ZIP `apssss.zip`, containing four consecutive Android app-drawer screenshots  
**Captured source date:** 2026-12-20 (ingestion date; screenshot capture date not independently established)  
**Canonical home:** `docs/APP_ATLAS/`

## Purpose

Create an evidence-traceable inventory of the applications visible in the user's app repository. Each candidate is to be identified, disambiguated, classified, researched against official sources, and linked to existing EKTA capabilities without assuming that an app is installed, open-source, offline-capable, or verified.

## Source evidence

| ID | Source file | Native dimensions | Notes |
|---|---|---:|---|
| APP-SRC-001 | `screen_1.jpg` | 1220 × 16285 | App names and icons visible |
| APP-SRC-002 | `screen_2.jpg` | 1220 × 22114 | App names and icons visible; overlaps other captures |
| APP-SRC-003 | `screen_3.jpg` | 1220 × 21942 | App names and icons visible; overlaps other captures |
| APP-SRC-004 | `screen_4.jpg` | 1220 × 22051 | Mixed Persian/English labels in upper section; lower section still requires segmented OCR and visual review |

Original image files remain the primary evidence. OCR is a discovery aid only and must not override visual verification. The ZIP archive and image files must be retained as source evidence with SHA-256 checksums when committed.

## Evidence and confidence states

- `OBSERVED_LABEL`: app label legible in a source image.
- `OCR_CANDIDATE`: label extracted by OCR but not visually confirmed.
- `ICON_ONLY`: icon visible, label unavailable.
- `IDENTITY_MATCHED`: exact app identity confirmed from developer/store evidence.
- `AMBIGUOUS`: multiple plausible apps or uncertain spelling.
- `DUPLICATE_CANDIDATE`: repeated label/icon; may be separate versions or shortcuts.
- `RESEARCHED`: official capabilities and platform details sourced.
- `VERIFIED`: claims cross-checked against authoritative sources; this does not mean the app was installed or tested.

## Classification model

Use a multi-label taxonomy rather than a single exclusive category:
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
19. Games and entertainment
20. Other / unresolved

## Record requirements

Every application record should contain: stable ID; observed label; normalized name; developer/publisher; package ID where available; category tags; concise description; capability list; supported platforms; pricing/licensing; offline/local execution; API/integration support; official website/store listing; GitHub repository; Hugging Face model/dataset/space links when relevant; evidence URLs and access date; confidence; duplicate/alias links; EKTA integration mapping; and review status.

Do not infer open-source status from an app name or from the existence of an unrelated GitHub project. Do not infer Hugging Face relevance unless an actual model, dataset, Space, or organization relationship is found.

## Current limitations

This initial intake is not a complete or verified catalog. Some OCR names are truncated, misspelled, duplicated, or ambiguous. The fourth source is currently icon-heavy with unreadable labels. No claim is made that every icon has been identified. Full research and image-to-record matching remain open.

## Next stages

1. Re-run OCR in image segments and manually inspect all screenshot rows.
2. Build a coordinate-indexed icon/label ledger for all four sources.
3. Resolve names against official Play Store/developer sources.
4. Deduplicate aliases and identify app variants.
5. Research GitHub and Hugging Face relationships.
6. Populate the structured catalog and validate against the schema.
7. Generate category indexes, duplicate report, unknown-icon queue, and EKTA integration map.
8. Add automated schema/link validation and publish a reviewed snapshot.

## Working indexes

- [Source extraction register](SOURCE_EXTRACTION_REGISTER.md) — OCR and visually observed label candidates, preserving uncertainty and repeats.
- [Source evidence manifest](SOURCE_EVIDENCE_MANIFEST.md) — dimensions, hashes and binary-storage status for the ZIP and original screenshots.
- [Provisional category index](PROVISIONAL_CATEGORY_INDEX.md) — candidate groupings for research triage; not final identity verification.
- [Application record schema](../../schemas/app-atlas-record.schema.json) — structured record contract.
