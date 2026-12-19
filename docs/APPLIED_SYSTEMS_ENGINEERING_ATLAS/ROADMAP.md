# ASEA Roadmap and Acceptance Gates

## Delivery stages
| Stage | Scope | Deliverables | Gate |
|---|---|---|---|
| A0 | Identity and repository integration | Atlas record, relations, scope, README, ADR | Registry/schema/link checks |
| A1 | Engineering foundations | System model, lifecycle, architecture patterns, evaluation | Peer review and terminology consistency |
| A2 | Structured records | JSON Schemas, templates, sample records, validators | Valid fixtures pass; invalid fixtures fail | <badge>IN PROGRESS</badge>
| A3 | Evidence-backed corpus | Reviewed sources, crosswalks, application cases | Claim-to-source traceability |
| A4 | Local discovery | Searchable local index and graph export | Offline retrieval and stable IDs |
| A5 | Engineering decision support | Trade-study templates and constraint-aware comparison | Reproducible calculations and sensitivity |
| A6 | Composition workbench | Requirement-to-architecture vertical slice | End-to-end demonstrator and tests |
| A7 | Integration adapters | SysML/ReqIF/FMI/OSLC or selected domain adapters | Compatibility and round-trip tests |
| A8 | Productization | User research, packaging, support and commercial validation | Paid pilot or documented customer evidence |

## First vertical slice
Use a bounded example such as a local-first edge sensing node: define mission and context; create measurable requirements; decompose into sensor, controller, power, storage, network and enclosure elements; define interface contracts; select local/edge/cloud allocation; identify failure modes and security boundaries; define verification cases; record a simulated or bench-tested configuration; validate an operational scenario; record evidence, deviations and decision rationale.

This is a proposed demonstrator, not an executed test.

## Acceptance criteria for v0.1.0
- [ ] Atlas identity and canonical path are registered.
- [ ] Atlas relationships resolve to existing registered IDs.
- [ ] Scope and exclusions prevent duplication of specialist atlases.
- [ ] System model distinguishes boundary, context, structure, behavior and evidence.
- [ ] Lifecycle distinguishes verification from validation.
- [ ] Architecture patterns include trade-offs and selection method.
- [ ] Metrics include definitions, conditions and limitations.
- [ ] Application examples identify components, risks and tests.
- [ ] Research register identifies source review gaps.
- [ ] Links and JSON registry validate.
- [ ] No existing canonical record is overwritten or moved.

## Maturity dimensions
Track content, data/schema, software/runtime, research/evidence, validation and product/commercial maturity separately. Do not calculate a blended completion percentage.

## Current status
The initial documentation package is being added as a feature-branch baseline. Schema execution, link checking, source verification, sample-record validation, runtime implementation and end-to-end demonstrator are pending until exact commands and evidence are recorded.

## Incremental implementation status (2026-12-19)

- Five JSON Schema record contracts authored: SystemCase, SystemElement, Requirement, InterfaceContract and VerificationRecord.
- Five example records authored for a local-first edge sensing node.
- A validator checks schema validity, example records and cross-record references.
- A focused GitHub Actions workflow and unit tests are added. Their execution result remains pending until GitHub reports the run.
- This is a schema-and-validation vertical slice, not a runtime composition engine or a tested physical system.
