# KNOT Engineering Implementation Plan

## Delivery strategy
Additive-only feature branch; no changes to main, existing registries, shared CI or runtime until integration review.

## WBS
| ID | Work package | Deliverable | Acceptance evidence |
|---|---|---|---|
| KNOT-WP-01 | Domain discovery | Physical knot source register and terminology | Each claim has source, scope and rights review |
| KNOT-WP-02 | Formal model | Node/edge/port/constraint specification | Model review and schema consistency |
| KNOT-WP-03 | Pattern mapping | Mapping records and anti-patterns | Assumptions and non-equivalences documented |
| KNOT-WP-04 | Data contract | JSON Schema and examples | Schema parse and positive/negative fixtures |
| KNOT-WP-05 | Static validator | Deterministic read-only CLI | Unit tests for IDs, references, edge types and cycles |
| KNOT-WP-06 | Graph analysis | Metrics and topology reports | Golden fixtures and algorithm tests |
| KNOT-WP-07 | Scenario simulator | Failure/retry/branch simulation | Deterministic scenario tests |
| KNOT-WP-08 | Workbench | Local-first graph editor | Accessibility, offline and import/export tests |
| KNOT-WP-09 | Integration | EKTA orchestration adapter proposal | Contract review; no duplicate runtime |
| KNOT-WP-10 | Product evaluation | User workflows and commercial test | Measured task completion and cost evidence |

## Initial acceptance gates
- Schema is strict and versioned.
- Example graph validates structurally.
- Invalid IDs/references/edge types/cycles are rejected.
- Validator is read-only and has no network or execution behavior.
- Tests run against exact branch revision.
- Every physical-to-software mapping states its limitations.
- No PASS status without captured test output.

## Current status
- Architecture, domain model, mapping, workflow and WBS documents: authored.
- Schema, example and validator: authored in this branch.
- Runtime execution, graph simulation, UI and adapters: NOT_IMPLEMENTED.
- Automated test execution and CI: NOT_RUN in this session.
