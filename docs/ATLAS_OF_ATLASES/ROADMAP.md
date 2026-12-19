# Atlas of Atlases — Roadmap

## V0.1 — Registry foundation
- [x] Establish AoA purpose and governance boundary.
- [x] Define registry schema and status vocabulary.
- [x] Seed repository-backed catalogue entries.
- [x] Separate conversation-requested atlas ideas into a candidate backlog.
- [x] Define federation relation vocabulary.
- [x] Add a stdlib-only offline registry validator.
- [x] Add a local-first read-only Atlas Explorer.
- [x] Add GitHub Actions validation workflow.
- [x] Document local explorer operation and limitations.
- [ ] Run repository CI and schema validation after integration.

## V0.2 — Registry validation
- Add deterministic JSON Schema validation and extend current stdlib validator to enforce the full schema contract.
- Add duplicate-ID, dangling-relation and missing-path checks.
- Add UKA field reference validation.
- Add a generated Markdown catalogue from JSON.
- Add CI workflow and fixtures for valid/invalid records.

## V0.3 — Atlas Explorer
- [x] Static/local-first explorer from registry files.
- [x] Search, status filter, atlas profiles and relationship list; upgrade relationship list to interactive graph.
- [x] Persian-first RTL with English technical identifiers retained.
- Export/import registry bundles without network dependency.

## V0.4 — Coverage and provenance
- Separate structural, content, source, review, runtime and test coverage.
- Evidence ledger for each maturity claim.
- Change history and version comparison.

## V0.5 — Federation adapters
- Versioned APIs and exchange formats.
- Controlled import staging and human approval.
- Specialist atlas connectors; no automatic canonical writes.

## Acceptance criteria
- Registry parses and validates against its schema.
- Every atlas ID is unique.
- Every relation endpoint resolves.
- Every repository-backed atlas path exists on the target branch.
- Candidate entries are visibly distinguished from repository-backed entries.
- No implementation or validation status is inferred from a title alone.
- Registry can be read offline without a database or hosted service.
