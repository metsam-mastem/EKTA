# GSA — Roadmap and Acceptance Gates

**Status:** PROPOSED | **Baseline:** 0.1.0

| Phase | Deliverable | Exit gate |
|---|---|---|
| P0 | Architecture, forest, institutional model, schema, source protocol | Consistency, reuse boundaries, schema validation |
| P1 | Jurisdiction profiles and source register | Legal claims have jurisdiction, issuer, version and effective status |
| P2 | Curated seed corpus | Provenance, status, owner and review date on each record |
| P3 | Typed graph and crosswalk | Existing EKTA predicates only; no dangling references/ID collisions |
| P4 | Architecture viewpoints | Scope, audience, assumptions, revision and model validation |
| P5 | Traceability workbench | Requirement-to-design and design-to-source paths traversable |
| P6 | Reference engineering labs | Reproducible tests, safety review and evidence bundles |
| P7 | Local-first explorer | RTL/LTR, offline browse, search, export and recovery tests |
| P8 | Comparative global coverage | Independently sourced and reviewed country profiles |
| P9 | Productization | User validation, licensing, support, cost and security review |

## First vertical slice
Use the hypothetical municipal water service to build one jurisdiction-specific source set, mandate/oversight map, capability model, engineering decomposition, requirement-to-test traceability, non-sensitive resilience exercise and evidence report. Do not start with a bulk country dump.

## Validation
Schema positive/negative tests; ID uniqueness; relation target resolution; provenance/jurisdiction requirements; effective-date consistency; source freshness; taxonomy crosswalk; conflict visibility; traceability completeness; RTL/LTR and accessibility when UI exists; reproducible engineering tests.

## Status
Use PROPOSED, RESEARCHED, VERIFIED, IMPLEMENTED, VALIDATED, NOT_RUN, BLOCKED, CONTESTED, DEPRECATED and UNVERIFIED. Execution evidence uses PASS, FAIL, NOT RUN and BLOCKED.

## Risks
False universality → jurisdiction profiles and explicit limits. Stale law → effective dates and source checks. Analogy mistaken for equivalence → typed mappings and review. Synthetic claims → provenance. Taxonomy duplication → UKA/EKTA reuse. Sensitive infrastructure disclosure → public-safe abstraction. AI overreach → citations and human review. Scope growth → vertical slices.

## Current evidence
Documentation/schema artifacts only. Runtime integration, corpus completeness, legal review, graph validation against live registries, engineering simulation, CI execution and usability testing are NOT RUN until exact evidence exists.
