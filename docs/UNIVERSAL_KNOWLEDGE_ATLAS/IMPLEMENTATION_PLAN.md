# Universal Knowledge Atlas — Implementation Plan

**Status:** PROPOSED / implementation-ready design package  
**Branch:** feat/universal-knowledge-atlas-v1

## Baseline constraints

1. Preserve all existing assets, IDs, taxonomy values, histories and project boundaries.
2. Do not edit the existing 26-territory engineering taxonomy to make it appear universal.
3. Keep canonical Git records as source of truth; derived indexes are rebuildable.
4. AI-generated records remain staged drafts until human/source review.
5. Keep the system local-first and vendor-neutral; no mandatory hosted API.
6. Treat content coverage and structural coverage as separate metrics.

## Work packages

| WP | Deliverable | Dependencies | Exit gate |
|---|---|---|---|
| UKA-01 | Universal field registry | Governance review | Unique IDs, stable definitions, owner and scope |
| UKA-02 | Crosswalk to current EKTA taxonomy | UKA-01 | Explicit mapping; unmapped values reported |
| UKA-03 | Record-family contracts | Existing schemas | Backward-compatible schemas and fixtures |
| UKA-04 | Lexical / multilingual model | Concept and source IDs | Sense-level links; no word=concept assumption |
| UKA-05 | Claim and evidence model | Source registry | Claim-level provenance and uncertainty |
| UKA-06 | Skill / practice model | Safety and quality governance | Prerequisites, procedure, assessment and safeguards |
| UKA-07 | Curated seed corpus | WP 01–06 | Every seed sourced, reviewed and traceable |
| UKA-08 | Runtime navigation | Current search and facets | Browse, filter, record detail and graph links |
| UKA-09 | Coverage and quality dashboard | Registry + validators | Structural/content coverage separated |
| UKA-10 | Federated atlas integration | Stable contracts | Specialist atlases remain independently governed |

## Suggested repository additions

- `taxonomy/universal-fields.yml` — top-level field families and stable IDs.
- `taxonomy/universal-crosswalk.yml` — explicit links to current territories and operational domains.
- `schemas/field.schema.json`, `schemas/lexical-entry.schema.json`, `schemas/claim.schema.json`, `schemas/skill.schema.json`.
- `encyclopedia/universal/` — curated records by field family.
- `references/universal/` — source registers and source evaluations.
- `tests/test_universal_atlas.py` — uniqueness, crosswalk, references and schema tests.

These are proposed paths. Create them only after inspecting current repository paths and avoiding collisions.

## Coverage metrics

Report at least:
- **Structural coverage:** registered fields / approved field inventory.
- **Record coverage:** populated fields / registered fields.
- **Evidence coverage:** records with adequate provenance / published records.
- **Review coverage:** reviewed records / candidate records.
- **Lexical coverage:** senses and language variants / identified lexical needs.
- **Relation coverage:** valid typed edges / published relationships.
- **Application coverage:** fields with examples, methods, skills or cases / populated fields.

Do not combine these into one opaque completeness percentage. A field can be structurally present but content-empty.

## Initial implementation boundary

This first package establishes the universal atlas contract and implementation sequence. It does not claim that all sciences, arts or human knowledge have been populated; it does not yet change the runtime API or frontend. The next safe code phase is to inspect the current taxonomy loader and schema validators, then add a separate universal registry and tests without changing existing registry semantics.
