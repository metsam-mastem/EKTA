# Knowledge Library Architecture

## 1. Logical model

```text
Repository Asset
  ├── has metadata → Asset Record
  ├── expresses → Concept / Lexical Sense
  ├── contains → Claim(s)
  │                └── supported / qualified / contradicted by → Evidence
  │                                                   └── derived from → Source
  ├── classified by → Taxonomy terms
  ├── related through → Controlled Graph Relations
  └── reviewed by → Review / Revision Record
```

The model is federated over existing files. It does not require a second copy of the knowledge corpus.

## 2. Asset classes

- `DOCUMENT`: Markdown, PDF, office document or technical note.
- `CONCEPT`: canonical concept identity record.
- `TAXONOMY`: classification registry or crosswalk.
- `STANDARD`: standard, regulation or normative specification.
- `SOURCE`: bibliographic or technical source record.
- `DATASET`: structured data or corpus with provenance.
- `METHOD`: method, technique, algorithm or procedure.
- `IMPLEMENTATION`: code, hardware design, tool or reproducible example.
- `EVIDENCE`: test result, measurement, observation or review artifact.
- `DECISION`: ADR, comparison or approved engineering decision.
- `PROJECT`: scoped project/subsystem documentation.
- `MAP`: graph, architecture, process or domain map.

Asset class is descriptive metadata; it must not replace the canonical knowledge-type taxonomy.

## 3. Identity and addressing

Use the existing canonical ID when one exists. New ID families require schema/governance approval before use. File paths and URLs remain locators. A stable asset identifier must survive path changes and must never be inferred from a filename alone.

Minimum asset metadata: stable ID (when governed), title, asset class, canonical path/URI, language, owning domain, taxonomy references, lifecycle status, revision, created/updated dates, content hash where generated, provenance and outgoing links.

## 4. Ingestion pipeline

```text
DISCOVER → INVENTORY → PARSE → IDENTIFY → CLASSIFY → EXTRACT CLAIMS
   → RESOLVE SOURCES → LINK EVIDENCE → VALIDATE → REVIEW → INDEX
```

- Discovery enumerates repository assets and external source candidates.
- Inventory records path, Git object, size and revision.
- Parsing extracts structure without changing source files.
- Identification resolves existing canonical IDs before proposing new records.
- Classification uses existing taxonomy values.
- Claim extraction preserves exact wording and source location.
- Source resolution reuses existing source IDs and flags duplicates for review.
- Validation checks schema, references, IDs and allowed predicates.
- Review determines publication maturity.
- Indexing updates derived search/catalog views.

## 5. Retrieval model

Support exact ID/path lookup, title and alias search, full-text search, faceted taxonomy search, lexical sense lookup, source-authority filters, claim-to-source traversal, graph neighborhood and learning/practice navigation. Search results must expose status, provenance, source revision and known uncertainty.

## 6. Quality controls

- Stable and unique identifiers.
- Referential integrity across assets, concepts, claims, sources and evidence.
- Controlled vocabulary validation.
- Exact citation locator when available.
- Source version and retrieval date for mutable web resources.
- Duplicate candidates reported, never silently merged.
- Broken links, missing owners, stale standards and unreviewed claims surfaced.
- Every generated view declares its source commit and generation method.

## 7. Integration constraints

Reuse EKTA's modular-monolith runtime, taxonomy, schema validation, evidence and provenance. Do not introduce a new database, search service, graph engine or microservice until a measured requirement and ADR justify it. Existing API contracts are not changed by this documentation package.
