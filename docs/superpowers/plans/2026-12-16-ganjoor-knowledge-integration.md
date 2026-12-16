# Ganjoor Knowledge Integration Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a complete, provenance-preserving, legally gated Ganjoor public-corpus adapter for EKTA with normalized graph, offline SQLite/FTS5 and NLP exports.

**Architecture:** Acquire an immutable upstream JSON snapshot, preserve raw bytes and source identity, map schema-versioned records into a normalized domain model, then generate independently validated graph and application projections. Do not store bulk upstream corpus files in EKTA Git unless rights are explicitly cleared.

**Tech Stack:** Python (existing EKTA conventions), JSON/JSON Schema, SQLite 3 / FTS5, JSONL, CSV, SHA-256, GitHub Actions.

**Spec:** [2026-12-16-ganjoor-knowledge-integration-design.md](../specs/2026-12-16-ganjoor-knowledge-integration-design.md)

## Global Constraints

- No direct writes to `main`; use isolated feature branches and PRs.
- Preserve existing canonical IDs, schemas, source records and open PRs.
- Pin upstream Ganjoor data to an immutable commit SHA.
- Do not acquire or export user-account-linked content.
- Do not redistribute bulk corpus or annotations while license status is unresolved.
- Preserve raw source bytes and source identifiers; normalization is an additional projection.
- No destructive deduplication; retain variants and evidence.
- Every completion claim requires fresh test/CI evidence.

## Review Focus

- Upstream schema changes or missing manifest files must block rather than silently produce partial data.
- Legacy versus current couplet indexing must not shift annotation anchors.
- Cross-book relations and recension-specific evidence must not be collapsed.
- Persian/Arabic normalization must not destroy source spelling or change hash identity.
- License ambiguity must block redistribution independently of technical validation.

---

### Task 1: Repository integration contracts

**Files:**
- Existing: `docs/GANJOOR_KNOWLEDGE_ATLAS/README.md`
- Existing: `DATA_ARCHITECTURE.md`, `INGESTION_AND_VALIDATION.md`, `SOURCE_REGISTER.md`
- Existing: this specification and plan

- [ ] Review EKTA identity, SOURCE, evidence, graph and artifact-acquisition contracts.
- [ ] Register the upstream project and snapshot through canonical SOURCE workflow; do not mint IDs locally.
- [ ] Define source-schema support matrix and reject unknown versions.
- [ ] Add JSON Schemas for normalized envelopes, source snapshots, entities and typed edges.
- [ ] Add schema tests for required provenance, IDs and source version.

### Task 2: Immutable source acquisition

**Files:**
- Create: `tools/ganjoor/acquire.py`
- Create: `tools/ganjoor/manifest.py`
- Create: `tests/ganjoor/test_acquisition.py`
- Create: `schemas/ganjoor/source-snapshot.schema.json`

- [ ] Test commit pinning, manifest parsing and path resolution with fixtures.
- [ ] Verify missing/malformed files cause a hard failure.
- [ ] Implement immutable commit pinning and manifest-driven URL resolution.
- [ ] Acquire all published JSON families and required index shards.
- [ ] Store raw artifacts outside Git; emit path, byte count, SHA-256 and retrieval metadata.
- [ ] Test repeat acquisition against the same snapshot for deterministic artifact manifests.

### Task 3: Schema-versioned normalization

**Files:**
- Create: `tools/ganjoor/adapters/v4.py`
- Create: `tools/ganjoor/normalize.py`
- Create: `schemas/ganjoor/normalized-entity.schema.json`
- Create: `tests/ganjoor/test_normalization.py`

- [ ] Write fixture tests for poets, category hierarchy, poems, sections and verses.
- [ ] Write fixture tests for people, aliases, places, relations, affiliations and attestations.
- [ ] Write fixture tests for devices, slots, concepts, tags, tag parts and annotation sources.
- [ ] Verify source raw text, order, original indices and source locators are retained.
- [ ] Implement deterministic mapping for schema version 4 only; add older adapters only when real source fixtures are available.
- [ ] Reject unknown enum values and unresolved references unless explicitly modeled as a finding.

### Task 4: Graph projection and integrity

**Files:**
- Create: `tools/ganjoor/graph.py`
- Create: `tests/ganjoor/test_graph_integrity.py`

- [ ] Test typed edge endpoint constraints and source evidence requirements.
- [ ] Test book-scoped relations and annotation anchors.
- [ ] Implement graph export using EKTA's canonical graph contracts.
- [ ] Report dangling references, cycles and unsupported relation classes.
- [ ] Verify all exported edges preserve provenance, confidence and temporal context when supplied.

### Task 5: SQLite and FTS5 application projection

**Files:**
- Create: `tools/ganjoor/sqlite_schema.sql`
- Create: `tools/ganjoor/build_sqlite.py`
- Create: `tests/ganjoor/test_sqlite_projection.py`

- [ ] Test cross-poet/category ownership and cross-poem verse/tag references.
- [ ] Test idempotent migrations and non-destructive upsert semantics.
- [ ] Implement source-scoped unique keys and composite consistency constraints.
- [ ] Implement FTS5 synchronization or atomic transactional rebuild.
- [ ] Verify `foreign_key_check`, `integrity_check`, table counts and Persian search smoke tests.

### Task 6: Deduplication and variant classification

**Files:**
- Create: `tools/ganjoor/dedup.py`
- Create: `tests/ganjoor/test_dedup.py`

- [ ] Test exact-byte, normalized-text and ordered-verse hashes separately.
- [ ] Test cross-poet and cross-book false-positive cases.
- [ ] Implement candidate generation without deleting or overwriting records.
- [ ] Store similarity method, score, normalization profile and review status.
- [ ] Keep canonical display selection separate from scholarly textual authority.

### Task 7: NLP and analytical exports

**Files:**
- Create: `tools/ganjoor/export_jsonl.py`
- Create: `tools/ganjoor/export_csv.py`
- Create: `tests/ganjoor/test_exports.py`

- [ ] Test canonical and all-variants JSONL profiles.
- [ ] Test annotation-aware verse exports and provenance preservation.
- [ ] Implement poem/variant lineage grouping for leakage-resistant dataset splits.
- [ ] Validate JSONL/CSV schemas and reconcile counts to normalized inputs.

### Task 8: End-to-end audit and release gate

**Files:**
- Create: `tools/ganjoor/audit.py`
- Create: `tests/ganjoor/test_end_to_end.py`
- Modify: `.github/workflows/validate.yml` only if existing CI patterns require it.

- [ ] Build a small synthetic fixture corpus and run the entire pipeline.
- [ ] Run the full EKTA test suite and relevant linters.
- [ ] Verify deterministic output hashes across repeated builds.
- [ ] Verify all source and license states; block distribution when rights are unresolved.
- [ ] Emit a machine-readable and human-readable audit report.
- [ ] Request independent code review, correct findings and rerun all gates.
- [ ] Open/refresh PR, resolve merge conflicts without rewriting unrelated work, and merge only after required checks and review are satisfied.

## Completion evidence

Record exact upstream commit, snapshot manifest hash, acquired file/byte counts, test command/output, CI run IDs, review findings, changed paths, merge commit SHA and post-merge verification. If any gate cannot run, mark it `NOT RUN` or `BLOCKED`; do not infer success.
