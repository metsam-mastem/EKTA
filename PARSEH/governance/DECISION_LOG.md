# Decision Log

## ADR-0001 — Independent project boundary
- Status: ACCEPTED
- Decision: PARSEH is maintained in its own root path and dedicated branch. It is not integrated into EKTA's existing knowledge domains or runtime.
- Rationale: prevent identifier, taxonomy, lifecycle and product-scope coupling.
- Consequence: PARSEH maintains its own schemas, CI, versioning and release process.

## ADR-0002 — Canonical data is versioned and typed
- Status: ACCEPTED
- Decision: JSON registries and JSON Schema are the initial canonical storage format.
- Rationale: portable, diffable, testable and local-first.
- Consequence: database adoption is deferred until scale and collaboration requirements justify it.

## ADR-0003 — Multi-axis classification
- Status: ACCEPTED
- Decision: separate domain, abstraction level, epistemic status and content type.
- Rationale: avoid mixing disciplinary category with confidence, hierarchy or ontology type.

## ADR-0004 — Provenance is mandatory for factual claims
- Status: ACCEPTED
- Decision: factual and historical claims require source records and evidence status.
- Rationale: separate sourced statements from interpretations and brand narrative.

## ADR-0005 — UI framework is not a project constraint
- Status: PROPOSED
- Decision: preserve previous application source as a baseline, but evaluate architecture before selecting the long-term runtime.
- Rationale: avoid binding project direction to a hosted builder or its credit model.

## ADR-0006 — No destructive repository operations
- Status: ACCEPTED
- Decision: no default-branch writes, merges, repository rename or cross-project moves.
- Rationale: enforce isolation and reversibility.
