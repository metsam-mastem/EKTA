# 04 — Record and evidence model

## 1. Canonical record strategy

Do not invent a parallel component schema. Extend EKTA's existing concept record and graph model. Use the existing ID convention and current schema in `schemas/concept.schema.json`.

Suggested record locations:
- General semiconductor concepts and device families: `encyclopedia/concepts/`
- Repeatable identification procedures: `encyclopedia/techniques/` or the established practice-library location after checking repository conventions.
- Research source evaluations: `research/`
- Board-specific observations and investigations: keep as research/work-item records until identity is resolved; do not publish guesses as canonical device facts.

The family atlas is a navigation document. It does not replace one-record-per-concept discipline.

## 2. Record identity

Use EKTA's canonical fields:
- stable `id`, `canonical_name`, `status`, `revision`, `created`, `updated`;
- `domains`, `layers`, `knowledge_types`, `aliases`, `confidence`, `sources`.

Recommended additional fields (subject to schema review before canonical machine validation):
- `manufacturer`, `part_number`, `ordering_code`, `family`, `device_class`;
- `top_markings`, `package`, `pin_count`, `pin_pitch`, `pin1_indicator`;
- `silicon_revision`, `die_revision`, `assembly_site`, `date_code_interpretation`;
- `architecture`, `isa`, `core`, `memory`, `peripherals`, `interfaces`;
- `supply_conditions`, `absolute_maximums`, `operating_conditions`, `temperature_grade`;
- `lifecycle_state`, `replacement_candidates`, `known_errata`;
- `claims`, `observations`, `unresolved_questions`, `review_history`.

These fields are proposals. Do not extend `concept.schema.json` until a concrete record set, migration strategy and validator tests are ready.

## 3. Claim-level evidence

A single source rarely proves every attribute. Store claims independently where possible:

| Claim | Evidence needed |
|---|---|
| Manufacturer and exact part number | Official product page, ordering code table or datasheet |
| Package and pinout | Exact package drawing and pin assignment |
| Electrical ratings | Datasheet tables with conditions and revision |
| ISA/core/microarchitecture | Architecture manual, core TRM or product brief |
| MCU peripherals | Reference manual plus exact device datasheet |
| Marking decode | Manufacturer marking guide or direct manufacturer confirmation |
| Lifecycle | Manufacturer PCN, product status or lifecycle notice |
| Replacement compatibility | Side-by-side official specifications and board constraints |

For each claim capture source ID, exact document revision, section/page/table, access date, extraction note, claim scope and review status. Preserve contradictory claims rather than averaging them.

## 4. Evidence hierarchy

1. Manufacturer datasheet, reference manual, architecture manual, errata, package drawing, PCN and official product page.
2. Standards body specification or official architecture consortium specification.
3. Manufacturer application note, evaluation-board schematic and official design files.
4. Reputable distributor data with traceable manufacturer attribution.
5. University, museum, technical archive and established engineering reference.
6. Community reverse-engineering, repair forums and personal blogs.
7. Search snippets, scraped catalogs and unattributed pinout sites.

Lower-tier sources can generate hypotheses but should not independently establish critical electrical or safety claims.

## 5. Typed relationships

Use existing controlled predicates from `taxonomy/relations.yml`:
- `IS_A`: MCU IS_A microcontroller.
- `PART_OF`: CPU core PART_OF SoC.
- `USES`: board design USES regulator IC.
- `DEPENDS_ON`: MCU firmware DEPENDS_ON peripheral clock.
- `IMPLEMENTS`: physical processor IMPLEMENTS an ISA.
- `EXTENDS`: architecture revision EXTENDS prior ISA.
- `CONTROLS`: MCU CONTROLS motor driver.
- `CONNECTS_TO`: PHY CONNECTS_TO MAC or physical medium.
- `ALTERNATIVE_TO`: candidate replacement ALTERNATIVE_TO original part (requires explicit compatibility assessment).
- `SUPERSEDES`: successor part SUPERSEDES predecessor only when manufacturer says so or evidence proves lineage.
- `DERIVED_FROM`: derived architecture or implementation DERIVED_FROM an identified source.

Do not use `RELATED_TO` as a substitute for a meaningful predicate when the relationship is known.

## 6. Confidence and status

EKTA confidence values remain `low`, `medium`, `high`; they are qualitative and require a written rationale. They are not probability percentages.

Maturity states remain the global EKTA vocabulary. A research document may be RESEARCHED while a specific chip identity remains PROPOSED. A concept may be IMPLEMENTED only when a specific implementation is documented; VALIDATED requires defined acceptance criteria and inspectable test evidence.

## 7. Data integrity and anti-patterns

- Never combine multiple order codes into one canonical part record if suffixes change package, temperature, speed, memory or qualification.
- Never conflate architecture name, microarchitecture, core IP, SoC product, package and board assembly.
- Never treat date code as guaranteed manufacturing date without decoding evidence.
- Never treat a family datasheet as proof that every family member implements every feature.
- Never publish pinout or operating voltage based on a visually similar package.
- Never scrape or redistribute copyrighted datasheet content beyond permitted use; retain citations and concise factual metadata.
- Never make a global completeness claim from a finite seed dataset.
