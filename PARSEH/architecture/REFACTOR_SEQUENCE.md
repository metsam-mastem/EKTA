# Application Refactor Sequence

## Rule
The recovered Lovable source is immutable reference material. Implement changes in a new PARSEH application workspace, not inside `source-baseline/lovable/`.

## Sequence A — Stabilize data contracts
- Define schemas for concept, term, relation, source, evidence, flashcard and review state.
- Normalize imported records and issue canonical IDs.
- Validate endpoints, predicates, inverse pairs, cycles and duplicates.
- Produce deterministic validation reports.

## Sequence B — Correct graph semantics
- Replace undirected traversal with predicate-aware directed traversal.
- Add incoming/outgoing/bidirectional filter modes.
- Add user-selectable start and destination.
- Add path cost and deterministic tie-breaking.
- Render arrowheads and accessible relation labels.
- Add tests for inverse, symmetric, directed and cyclic cases.

## Sequence C — Separate application state
- Domain registry is read-only canonical data.
- User annotations and review states are separate local data.
- Use repository interfaces.
- Use IndexedDB for structured records and schema-versioned migrations.
- Keep small preferences in LocalStorage only.

## Sequence D — Rebuild minimal RTL UI
- Document language and direction set correctly.
- Build responsive shell and compact navigation.
- Build search, concept detail and relation list before graph canvas.
- Progressive disclosure for evidence, filters and metadata.
- Add keyboard, screen-reader, contrast and reduced-motion checks.

## Sequence E — Learning engine
- Migrate the 20-card deck to the canonical card schema.
- Add FSRS scheduler adapter.
- Preserve review history and never silently reschedule during algorithm upgrades.
- Add delayed-retention and retrieval-quality metrics.

## Sequence F — Release and portability
- Verify clean install, build, typecheck, lint, unit, integration and E2E tests.
- Verify offline startup and export/import round-trip.
- Audit licenses, dependency vulnerabilities and assets.
- Produce versioned portable release and recovery bundle.

No sequence is considered complete until its acceptance tests pass.
