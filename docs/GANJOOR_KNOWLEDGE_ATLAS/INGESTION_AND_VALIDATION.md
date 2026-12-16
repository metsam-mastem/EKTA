# Ganjoor Acquisition, Transformation and Validation

## 1. Acquisition protocol

1. Read the upstream repository metadata and default branch head.
2. Resolve and pin one immutable commit SHA.
3. Fetch `manifest.json` from that commit.
4. Validate required manifest fields and supported `SchemaVersion`.
5. Resolve every URL template from the manifest; do not invent paths from IDs or slugs.
6. Acquire every published poet, category and poem file referenced by the manifest hierarchy.
7. Acquire all published top-level datasets and all index shards required to resolve their references.
8. Store exact response bytes in a local raw archive; calculate SHA-256 and byte size.
9. Record HTTP status, final URL, retrieval time, upstream commit and source path.
10. Stop on missing, malformed, unexpected or rights-blocked source data; never silently skip.

The upstream documentation describes the ID-index shard calculation and poem/category URL resolution. The manifest remains authoritative; hard-coded path templates are prohibited.

## 2. Acquisition boundaries

Only public, allowlisted data from `ganjoor/ganjoor-data` is in scope. Do not import comments, bookmarks, reading history, account data, private moderation data or edit history. Do not use authenticated endpoints to bypass the published-data boundary.

The static dataset does not currently expose search as an endpoint; local search is built from acquired data.

## 3. Transform pipeline

`DISCOVER → PIN → ACQUIRE → HASH → PARSE → VALIDATE_SOURCE → NORMALIZE → MAP → VALIDATE_GRAPH → DEDUPLICATE → BUILD_SQLITE → BUILD_FTS → EXPORT → AUDIT`

Each stage is independently repeatable and records input/output artifact hashes, tool version, configuration, counts and findings. Failed stages do not publish partial outputs as valid snapshots.

## 4. Required validation

### Source completeness
- manifest counts reconcile with acquired entity counts;
- every poet path resolves;
- every category and poem reference resolves;
- every declared index shard is fetched and parsed;
- all referenced top-level JSON datasets are present;
- no unexpected file is interpreted as content.

### Structure and referential integrity
- unique upstream IDs within each entity namespace;
- category parent references resolve and are acyclic;
- category parent and child poet ownership is consistent;
- every poem references a valid poet and category;
- every verse/section belongs to the expected poem;
- person/place/tag/device/concept/source references resolve;
- attestation couplet indices resolve under the source schema's indexing rules;
- person relations retain book/collection evidence context.

### Text and order
- raw source text is preserved exactly;
- ordered children preserve source order and original indices;
- zero-based/legacy index conventions are applied only by schema-specific adapters;
- Unicode normalization is deterministic and separately versioned;
- empty text and malformed Unicode are reported, not silently rewritten.

### Deduplication
- exact duplicate detection is deterministic;
- normalized duplicate candidates are traceable to normalization profile;
- near-duplicate similarity records method and threshold;
- no source row is deleted or overwritten;
- canonical display selection is deterministic and explicitly scoped;
- variants and cross-recension evidence remain accessible.

### SQLite and search
- `PRAGMA foreign_keys=ON` is active for every validation connection;
- `PRAGMA foreign_key_check` returns zero rows;
- `PRAGMA integrity_check` returns `ok`;
- expected table counts reconcile with the normalized manifest;
- FTS row count reconciles with eligible verse records;
- FTS query smoke tests cover Persian letters, Arabic variants, diacritics and phrase search;
- FTS is rebuilt atomically or maintained by verified triggers.

### Export
- JSONL parses line-by-line and each record validates against its schema;
- all export records preserve snapshot and provenance identifiers;
- canonical-only and all-variants profiles reconcile to source totals;
- train/test splits prevent poem/variant leakage;
- CSV outputs declare encoding and column schema.

## 5. Audit report

Each build emits:
- source repository, immutable commit and manifest hash;
- schema version and generation timestamp;
- expected and acquired counts by entity/file family;
- bytes acquired and SHA-256 manifest;
- missing/extra files and parse errors;
- graph edge totals and unresolved references;
- category/poem/verse ordering anomalies;
- duplicate counts by exact/normalized/near-duplicate class;
- SQLite integrity and foreign-key results;
- FTS row/query checks;
- export totals and schema-validation results;
- per-artifact license status and redistribution decision;
- exact tool/config versions and execution timestamp.

Use `PASS`, `FAIL`, `NOT RUN` and `BLOCKED`. A count copied from upstream is not a locally verified count.

## 6. Known issues in the supplied Ganjoor Omni-DB draft

The supplied draft is a useful conceptual starting point, but it is not safe to adopt unchanged:

1. `INSERT OR REPLACE` can delete/reinsert rows and break or cascade references; use explicit upsert/update semantics and stable source keys.
2. Deduplication across all poets/books can collapse distinct attributions or recensions; scope candidate groups and preserve source identity.
3. Empty poems use synthetic hashes; keep empty/malformed records as validation findings, not dedup candidates.
4. FTS5 is not synchronized on later writes; add verified triggers or a transactional rebuild contract.
5. `recitation_timings` does not prove that the verse belongs to the poem referenced by the recitation; enforce cross-entity consistency.
6. Category parent/poet and poem/category/poet consistency are not enforced by the current foreign keys.
7. `verse_order` and `verse_position` need source-specific uniqueness/ordering rules and migration-safe constraints.
8. `normalize_clean` contains a no-op ZWNJ replacement and the proposed letter mappings can alter scholarly spelling; preserve raw forms and version the normalization profile.
9. `rhyme_ending = last_token[-2:]` is not a valid general rhyme analyzer.
10. Near-duplicate classification is described but not implemented.
11. The source format includes sections and structured literary tags, people, places, temporal tags and evidence that the draft schema omits.
12. The script assumes a custom JSON bundle shape; an upstream schema-versioned adapter is required.
13. Audit events should be transactional and include snapshot/tool/config provenance.
14. Rebuilding FTS and statistics must be repeatable and verified against source counts.

These are design findings, not claims that a tested implementation exists.

## 7. Acceptance gates

A snapshot is `VALIDATED` only if all mandatory source, graph, database and export checks pass. Rights review is a separate gate: validation does not imply redistribution permission. Any failed mandatory check blocks publication of derived application artifacts.
