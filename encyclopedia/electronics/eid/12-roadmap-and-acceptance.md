# EID Roadmap and Acceptance Criteria

**ID:** EKTA-EID-PLAN-0001 · **Revision:** 0.1.0 · **Status:** PROPOSED

## Work packages
| WP | Scope | Deliverable / exit gate |
|---|---|---|
| WP00 | Charter and integration | parent EKTA review |
| WP01 | Identification SOP | technician walkthrough and review |
| WP02 | Data contract | case, component, marking, datasheet and package schemas + valid/invalid fixture tests |
| WP03 | Source research | reviewed standards/source register |
| WP04 | Pilot cases | at least five varied, independently reproducible cases |
| WP05 | Benchmark | labelled image set and ground-truth source links |
| WP06 | Tooling | deterministic case, schema, taxonomy and cross-reference validators |
| WP07 | Search adapters | provenance-preserving manufacturer/distributor results |
| WP08 | Datasheet extraction | page/table/figure anchored extraction |
| WP09 | Atlas UI | read-only EID browser workbench, case search/detail and taxonomy views |
| WP10 | Quality evaluation | false-positive analysis and confidence calibration |

## Documentation gate
All documents have IDs/revisions/status/scope; terminology matches EKTA; no unsupported technical claim is stated as fact; references have issuer and access metadata; safety/copyright boundaries are explicit.

## Case gate
Original evidence preserved; observations separate from interpretation; alternatives/conflicts recorded; exact MPN/suffix/package verified or unresolved; datasheet claims page-anchored; independent reviewer can reproduce decision.

## Automation gate
Deterministic validation; ambiguous glyph/suffix mismatch fixtures; source and claim traceability; no automatic promotion to VERIFIED; fail-safe behavior on missing/conflicting inputs.

## Benchmark design
Include multiple device classes/packages; good and poor photos; rotated, faded, occluded and damaged marks; shared top marks; logo variants; obsolete products; near-identical suffixes; counterfeit/remarked examples where lawfully available; in-circuit and removed-part cases. Split by manufacturer/family and physical sample to prevent leakage. Report top-1/top-k, abstention, false-positive identity rate, character error rate, package accuracy and calibration. Do not optimize only for forced top-1 answers.

## Release gates
0.1.0 documentation baseline; 0.2.0-dev.1 read-only case runtime, schemas, taxonomy registry, validators and browser workbench (CI-tested; SOP still requires qualified field review); 0.2.0 stable after SOP review and field walkthrough; 0.3.0 validated manual workflow; 0.4.0 deterministic source/datasheet tooling; 0.5.0 experimental human-reviewed image assistant; 1.0.0 only after benchmark, independent reproduction, safety review and stable schema.

## Risks
False positive from shared marks; stale docs; suffix/package mismatch; OCR/AI hallucination; counterfeit parts; unsafe tests; copyright; taxonomy drift; benchmark leakage; uncalibrated confidence.

## Immediate next actions
1. Review baseline.
2. Resolve EID-CASE-0001 with new images and primary evidence.
3. Create five pilot cases spanning semiconductor, IC, passive, electromechanical and module.
4. Define JSON Schema and validator fixtures.
5. Review test SOP with qualified technician before high-voltage use.