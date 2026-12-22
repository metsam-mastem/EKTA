# Ganjoor Knowledge Integration — Design Specification

**Date:** 2026-12-16  
**Domain:** GKI / Ganjoor Knowledge Integration  
**Status:** RESEARCHED design baseline; implementation NOT RUN.

## Intent

Build an EKTA-owned, maintainable integration that acquires the official public Ganjoor corpus as an immutable, provenance-preserving input and produces normalized knowledge graph, offline search and NLP/analysis projections. It must preserve the upstream source model and keep source content, derived content and EKTA-authored explanations legally and technically distinct.

## Goals

- Cover the full published public export, not only poet/poem/verse rows.
- Preserve hierarchy, source order, source identifiers, schema versions and annotation evidence.
- Support reproducible offline SQLite/FTS5 and JSONL/CSV/graph outputs.
- Make duplicate and variant handling non-destructive.
- Reuse EKTA identity, SOURCE, evidence, artifact and graph contracts.
- Make rights status explicit for every source/artifact class.
- Keep the implementation independently testable and modular.

## Non-goals

- Reimplement Ganjoor's website or backend.
- Acquire comments, bookmarks, private notes, user profiles, reading history, moderation or edit history.
- Treat the old desktop SQLite release as the current authoritative source.
- Copy the entire upstream dataset into EKTA Git before rights clearance.
- Claim scholarly authority for upstream annotations or algorithmic analyses.
- Build an audio/manuscript archive before those source assets and rights are independently established.

## Approaches considered

### A. Bulk-copy upstream JSON into EKTA
Fast to prototype, but couples EKTA to upstream file layout, creates a large duplicate corpus, and has unresolved redistribution rights. Rejected.

### B. Use only the legacy SQLite database
Convenient for initial application use, but the documented desktop release is historical and does not expose the current richer public annotations and indexes. Rejected as the canonical acquisition path; may be retained as a separately labeled legacy comparison source.

### C. Pinned upstream snapshot + normalized adapter + generated projections
Uses the official manifest and schema-versioned JSON export, pins an immutable commit, retains raw data outside Git with checksums, and produces normalized graph/database/export projections. Keeps rights and source provenance explicit. **Selected** because it is reproducible, extensible, and avoids treating a serialization or application database as the knowledge model.

## Architecture decisions

1. **Canonical input:** official `ganjoor/ganjoor-data` public export; immutable commit pin required.
2. **Raw archive:** local/external artifact storage, not committed to EKTA by default.
3. **Normalized model:** source-scoped IDs and lossless raw payload retention; no global ID collision assumptions.
4. **Graph model:** typed nodes/edges with attestation and source evidence.
5. **Application model:** generated SQLite/FTS5 projection with explicit migrations and integrity checks.
6. **NLP model:** versioned JSONL profiles with provenance and no train/test leakage across variants.
7. **Rights:** repository-level missing license means redistribution BLOCKED until confirmed; software license does not license data.
8. **Workflow:** feature branch and PR; no direct main writes; preserve existing open PR #292 and all unrelated branches.

## Constraints

- Current observed upstream manifest: schema 4; generated 2026-12-13; 248 poets and 140064 poems. These are upstream-declared values only.
- Public export excludes user-account-linked material; GKI must preserve that boundary.
- Literary annotations can have independent source licenses and machine-origin metadata.
- Current source schema has zero-based couplet indexing; legacy versions differ.
- Existing EKTA license and SOURCE policies govern EKTA-authored additions and third-party acquisition.
- No full-corpus extraction, tests, CI or merge status may be claimed without fresh evidence.

## Success criteria

The complete integration is accepted only when a pinned snapshot is fully acquired, every file hashed, every schema family mapped, graph/database/export checks pass, rights are resolved for each distributed artifact, and a reproducible build report is retained. Documentation and design completion alone do not satisfy these criteria.
