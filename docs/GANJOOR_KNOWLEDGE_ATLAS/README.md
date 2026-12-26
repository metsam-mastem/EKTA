# Ganjoor Knowledge Integration Atlas
**Atlas of Atlases ID:** `EKTA-ATL-000023`  

**Domain ID:** GKI  
**Version:** 0.1.0  
**Status:** RESEARCHED / DESIGN BASELINE; implementation and full-corpus acquisition NOT RUN.  
**Upstream:** https://github.com/ganjoor/ganjoor-data  
**API reference:** https://github.com/ganjoor/ganjoor-data/blob/main/API.md

## 1. Purpose

Integrate the published Ganjoor Persian-literature corpus into EKTA as a provenance-preserving, versioned knowledge resource. The integration supports offline reading/search, corpus research, computational literary analysis, NLP dataset construction, graph exploration and future applications without coupling EKTA's knowledge model to one upstream serialization.

This domain is an adapter and knowledge projection over Ganjoor's published data. It does not replace Ganjoor, claim ownership of its content, or ingest user-account-linked material.

## 2. Scope

Included source domains, when present in a pinned upstream snapshot:

- poets and biographical metadata;
- hierarchical categories, books, collections and ordering;
- poems, sections, verses/couplets, metre and rhyme;
- people, aliases, life dates, locations and attested relations/affiliations;
- geotags, person tags and evidence references;
- literary devices, concepts, slots, spans, tags and annotation sources;
- upstream schema, publication state and machine-generation provenance.

Out of scope for the public-data adapter: comments, bookmarks, user profiles, reading history, private notes, moderation history, edit/correction history and other account-linked information. Do not query or scrape authenticated endpoints to obtain them.

Audio, recitation, manuscript images and scans are separate optional source classes. Their availability and rights must be established independently; they are not assumed to be present in the public JSON export.

## 3. Architecture

The integration has six separable layers:

1. **Upstream acquisition:** fetch the official manifest and all referenced files from an immutable upstream commit.
2. **Raw evidence archive:** retain the exact acquired bytes outside Git, with source path, commit, retrieval time, byte count and SHA-256.
3. **Normalized corpus model:** map upstream entities into stable internal records while retaining upstream IDs, paths and source fields.
4. **Knowledge graph projection:** expose typed entities and evidence-bearing relations for EKTA's graph and cross-domain atlas.
5. **Application projections:** build SQLite/FTS5 for offline use and JSONL/CSV exports for NLP and analysis.
6. **Validation and release:** run schema, referential, ordering, count, deduplication, license and reproducibility checks; publish a versioned manifest.

No layer may overwrite the raw source. Transformations are deterministic and versioned.

## 4. Relationship to EKTA

- Register the upstream project and each acquired snapshot through EKTA's canonical SOURCE identity workflow; GKI source references are not a parallel source registry.
- Reuse canonical identity, evidence, graph-edge and artifact-acquisition contracts where available.
- GKI owns only its domain mapping, import adapter, validation profile and derived projections.
- Cross-domain links to language systems, literary arts, history, geography, NLP and signal/audio analysis use typed references; do not copy their taxonomies into GKI.
- Do not modify existing canonical IDs or other atlas packages as part of this integration.

## 5. Identity and preservation

- Preserve every upstream numeric ID in a namespaced field such as `ganjoor:poem:123`; never treat an upstream integer as a globally unique EKTA ID.
- Preserve exact source text and source JSON separately from normalized and search forms.
- Preserve category/poem ordering and all source hierarchy.
- Treat duplicate detection as an annotation and relation, never as deletion.
- Distinguish exact duplicate, normalized-text duplicate, near duplicate, alternate recension, quotation, reference and editorial variant. A similarity score alone cannot prove identity.
- Do not collapse records across different poets/books/recensions without evidence and a reviewed rule.
- Every derived record must resolve to a snapshot and source artifact hash.

## 6. License and distribution gate

The public-data repository currently reports no repository-level license in GitHub metadata. The upstream service code is GPL-3.0, which is not a license grant for the poetry corpus or its annotations. Each source class and imported annotation source needs its own rights review.

Until the data license and per-component rights are verified:
- store source links, metadata, schemas and EKTA-authored adapters/docs in this repository;
- do not commit a bulk copy of the corpus, poems, annotations, images or audio;
- keep local acquisition opt-in and local-only;
- mark redistribution as BLOCKED;
- preserve attribution and any annotation-source license when rights are established.

Public visibility, an API endpoint or a downloadable archive does not by itself establish redistribution permission.

## 7. Release outputs

A validated snapshot may generate:
- normalized SQLite database with foreign keys and FTS5;
- JSONL corpus records for NLP;
- CSV analytical extracts;
- graph node/edge exports;
- source and license manifests;
- quality report with exact input snapshot, counts, checks and failures.

The outputs are reproducible build artifacts, not checked-in corpus copies by default.

## 8. Acceptance criteria

- [ ] Upstream snapshot is pinned to an immutable commit.
- [ ] Every acquired file has SHA-256, byte size and source path.
- [ ] All source schema versions are explicitly handled or rejected.
- [ ] All public-data entity classes and typed relationships are mapped or listed as unsupported.
- [ ] Raw text and source metadata remain lossless.
- [ ] Referential integrity, hierarchy, ordering and index integrity are validated.
- [ ] Deduplication is non-destructive and provenance-aware.
- [ ] SQLite/FTS5 and NLP exports are reproducible.
- [ ] Rights status is recorded per source/artifact; blocked material is not redistributed.
- [ ] No full-corpus acquisition or implementation status is claimed without run evidence.

## 9. Related specifications

- [Data architecture](DATA_ARCHITECTURE.md)
- [Ingestion and validation](INGESTION_AND_VALIDATION.md)
- [Source register](SOURCE_REGISTER.md)
- [Design specification](../superpowers/specs/2026-12-16-ganjoor-knowledge-integration-design.md)
- [Implementation plan](../superpowers/plans/2026-12-16-ganjoor-knowledge-integration.md)
