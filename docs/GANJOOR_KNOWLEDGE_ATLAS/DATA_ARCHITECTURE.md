# Ganjoor Corpus Data Architecture

## 1. Source model

The official public export is a static, Git-tracked JSON dataset. The manifest is authoritative for schema version, generation timestamp, counts, poet list and URL templates. Fetch from an immutable commit SHA, not `main` or a moving CDN alias, for reproducible builds.

Primary source families documented by upstream:

| Source family | Upstream objects | GKI projection |
|---|---|---|
| Literary corpus | poets, categories, poems | Poet, Collection, Poem |
| Poem structure | sections, verses, metre, rhyme | PoemSection, Verse, Metre, Rhyme |
| Historical people | people, aliases, life dates | Person |
| Geography | locations, geotags | Place, TemporalOrGeographicTag |
| Relations | person relations, affiliations, evidence | PersonRelation, Affiliation, Attestation |
| Literary annotation | devices, slots, concepts, tags, sources | LiteraryDevice, AnnotationSlot, LiteraryConcept, LiteraryAnnotation, AnnotationSource |
| Indexes | ID shards, person-tag shards, device-tag indexes | SourceIndex (validation/acquisition aid) |

The upstream API documentation defines poem verse indices as zero-based for current schema, with legacy schema versions having different conventions. Preserve source values and schema version; convert only in a version-specific adapter.

## 2. Record envelope

Every normalized entity or assertion must carry an envelope:

- `gki_id`: stable internal identifier issued under the GKI identity namespace;
- `entity_type`;
- `upstream_namespace` = `ganjoor`;
- `upstream_id` and/or `upstream_path`;
- `snapshot_id`;
- `source_artifact_sha256`;
- `source_schema_version`;
- `source_locator` (JSON pointer or file path plus entity key);
- `raw_payload_ref` or lossless raw field storage;
- `transformation_version`;
- `created_at` and `validation_status`.

Do not mint a new canonical EKTA identity outside the repository's identity issuance process. The envelope is a logical contract, not authorization to create IDs independently.

## 3. Core entities and attributes

### Poet
Upstream ID, nickname, URL/path, biography fields, chronology and all additional upstream fields. Do not infer birth/death dates or literary school from names.

### Category / Collection
Upstream ID, parent ID, poet ID, title, URL/path, description, order, category type and source metadata. Validate parent cycles and same-poet hierarchy constraints. Keep book/collection distinctions from upstream.

### Poem
Upstream ID, category ID, poet ID, title, URL/path, order, poem format, metre, rhyme, sections, verse list and all tags. Preserve source ordering and source-level publication context.

### PoemSection and Verse
Preserve section identity, ordering, section type, verse/couplet order and exact upstream indices. Retain raw text and source markup. A verse is not assumed to be exactly two hemistichs: model source-defined verse/section structures without coercion.

### Metre and Rhyme
Store upstream metre identity, display name, rhythm/pattern fields and poem association. Store rhyme-analysis output as a sourced assertion with method/version; do not infer metre or rhyme from a simplistic suffix heuristic.

### Person, Place and Attestation
Preserve aliases, descriptions, dates, place IDs, coordinates and relation evidence. A family relation can vary by book/recension; preserve MasterCatId and evidence couplets. Do not create a universal family tree by dropping attestation context.

### Literary annotation
Preserve device, category, definition, example, slot schema, slot kind, required/multiple flags, concept hierarchy, tag origin, machine-generated flag, uncertainty, source key, couplet index, hemistich and word spans. Word offsets are source-contract-specific and must not be silently recalculated after normalization.

## 4. Text representations

Keep separate fields:
- `raw_text`: exact source text or source payload representation;
- `display_text`: lossless rendering text after only documented structural decoding;
- `normalized_text`: normalized Unicode and Persian orthography for comparison, with a reversible transformation record where possible;
- `search_text`: search-oriented form, e.g. diacritic-insensitive and tatweel-free;
- `token_stream`: optional versioned NLP tokenization, never substituted for source text.

Normalization rules are profile-versioned. Persian/Arabic letter substitutions are not universally semantics-preserving: preserve original code points, record the profile, and avoid applying `ة→ه`, `ؤ→و` or `ئ→ی` indiscriminately to source evidence. Search normalization may be more aggressive than canonical comparison.

## 5. Deduplication and textual variants

Use a layered comparison model:
1. exact source-byte hash;
2. normalized full-poem text hash;
3. ordered verse-sequence hash;
4. candidate near-duplicate similarity;
5. editorial/recension relation based on evidence.

A canonical display choice is a projection policy, not a claim that one witness is textually authoritative. Keep all source records. Canonicalization must be scoped by source collection and identity policy; same text in two books or by different attributed poets is not automatically one poem.

Required relation types include `exact_source_duplicate`, `normalized_text_duplicate`, `near_duplicate_candidate`, `variant_of`, `quoted_in`, `references`, `same_metre_as`, and `commentary_on`. Each edge records direction, evidence, score/method where applicable, and review status.

## 6. SQLite application projection

SQLite is a generated application artifact. The schema must include:
- source_snapshots and source_artifacts;
- poets, categories, poems, sections, verses;
- metres/rhymes;
- people, aliases, places, relations, affiliations and attestations;
- literary devices, slots, concepts, tags and tag parts;
- typed poem/entity relations;
- audit events and validation findings;
- FTS5 search projection.

Use composite foreign keys or validation constraints to prevent cross-poet category parents, poems linked to categories of another poet, and recitation/tag references to unrelated poems. Enforce uniqueness for source-scoped upstream IDs and ordered children where the source contract allows it. Add FTS synchronization triggers or rebuild the index transactionally and verify row counts. Use migrations rather than destructive `INSERT OR REPLACE` behavior.

## 7. NLP and analytical projections

JSONL records must include source snapshot, upstream IDs, provenance, source schema version, poem metadata and ordered sections/verses. Provide separate export profiles:
- canonical display projection;
- all source records including variants;
- verse-level corpus;
- annotation-aware corpus;
- training/evaluation splits grouped by poem/source lineage to prevent leakage.

Never export user data. Never remove provenance from model-training or evaluation records. Training eligibility is a separate rights and quality decision.

## 8. Explicit non-equivalences

- Ganjoor poet is not necessarily a modern author identity with verified biographical facts.
- Category is not always equivalent to a printed book or critical edition.
- Verse/couplet is not interchangeable with hemistich, line, stanza or section.
- Upstream metre label is not a locally re-evaluated prosodic proof.
- Literary tag is an annotation, not necessarily a scholarly consensus.
- AI-origin annotation is not human-verified evidence unless upstream records that review.
- A public-data export is not the full production database.
