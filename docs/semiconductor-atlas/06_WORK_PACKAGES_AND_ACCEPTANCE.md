# 06 — Work packages and acceptance

## 1. Delivery strategy

Build depth and evidence before attempting broad part-number coverage. Keep the work incremental and reviewable.

| WP | Work package | Deliverables | Exit criteria |
|---|---|---|---|
| WP01 | Governance and taxonomy crosswalk | Scope, existing EKTA axis mapping, ID policy | No duplicate territory/domain taxonomy |
| WP02 | Identification protocol | Bench procedure, candidate scoring, safety gates | Review by hardware practitioner; no unsafe unknown-pin instructions |
| WP03 | Device family atlas | Historical-to-current family map | Family boundaries and distinctions documented |
| WP04 | Record and evidence model | Claim/source model and concept examples | Compatible with current EKTA schema or explicitly proposed extension |
| WP05 | Historical processor atlas | Curated timeline and lineage records | Every named device linked to primary/credible sources |
| WP06 | Logic and analog IC atlas | Functional families and representative families | Distinguish function, logic family and package |
| WP07 | MCU/MPU/SoC atlas | Architecture, peripherals, interfaces and memory models | Exact variants and documentation revisions tracked |
| WP08 | Chipset/platform atlas | Legacy and current platform topology | Integrated vs discrete platform functions distinguished |
| WP09 | Marking and package research | Manufacturer marking guides, package crosswalk | No marking-only identity claims |
| WP10 | Tooling and lab methods | Measurement/programming workflows and compatibility | Safety review and equipment constraints documented |
| WP11 | Data seed and validation | Canonical records, schema and relation tests | CI validation passes; source coverage measured |
| WP12 | Search/runtime integration | Facets, family filters, cross-links | No runtime behavior changed without tests and separate review |

## 2. First vertical slice

The first practical slice should focus on a manageable, high-value subset:

1. One unknown-chip identification case with raw markings and board context.
2. One legacy 8-bit MCU/MPU family and one representative datasheet.
3. One modern 32-bit MCU family with datasheet, reference manual and errata.
4. One modern application processor/SoC family.
5. One logic IC family (74xx/4000) and one analog/power family.
6. One memory family and one chipset/platform controller example.

This creates a reusable evidence pattern before expanding to thousands of part numbers.

## 3. Quality gates

### Content gate
- Canonical identity and aliases are unambiguous.
- Classification uses existing registry values.
- Definitions distinguish neighboring device categories.
- Claims are tied to specific evidence.
- Source revisions, dates and limitations are recorded.
- Conflicts and unknowns remain visible.

### Hardware safety gate
- No unverified pinout, supply or absolute maximum claim.
- Test procedure names instruments, conditions and limits.
- Energized tests require an explicit safe setup.
- Programming/debug instructions match exact device and voltage.
- High-energy and mains-connected equipment is excluded or separately reviewed.

### Repository gate
- Files use established naming and directory conventions.
- Stable IDs are unique and never recycled.
- Links resolve; references are traceable.
- Existing validators and tests remain unchanged unless an evidenced requirement calls for an update.
- Any schema change includes fixtures, migration notes and tests.
- No existing file is rewritten merely to fit this work package.

### Status gate
- PROPOSED: scope or candidate model awaiting evidence/review.
- RESEARCHED: source-backed investigation performed.
- VERIFIED: specific identity/claim independently checked.
- IMPLEMENTED: a concrete implementation exists and is identified.
- VALIDATED: stated acceptance tests passed with evidence.
- NOT_RUN/BLOCKED: explicit reason recorded.

## 4. Regression protection

Before changing runtime, schemas, validators or canonical taxonomy:
1. Inspect current tests and CI commands.
2. Add a failing test for new behavior.
3. Make the smallest change.
4. Run focused tests and the full repository suite.
5. Compare generated artifacts and search facets.
6. Report exact commit, commands, results and remaining gaps.

This initial document-only package does not require runtime code changes. Do not modify the runtime or validator in WP01–WP04 unless a separately reviewed gap requires it.

## 5. Non-goals for version 0.1.0

- Exhaustive global semiconductor database.
- Automatic OCR/marking identification.
- ML image classifier claiming exact chip identification.
- Automatic electrical testing or programmer probing.
- Automatic BOM replacement recommendations.
- Runtime UI changes or database migration.
- License changes to EKTA.

## 6. Acceptance checklist for this document package

- [x] Parent project and canonical repository identified.
- [x] Existing taxonomy axes reused.
- [x] Device families separated by function and architecture.
- [x] Historical and contemporary scope represented.
- [x] Unknown-device identification protocol specified.
- [x] Evidence and confidence rules specified.
- [x] Safety stop conditions specified.
- [x] Work packages and acceptance gates specified.
- [ ] Existing EKTA CI and document validators executed against this branch.
- [ ] Hardware-domain reviewer approval.
- [ ] Owner approval and merge to main.

The unchecked items remain open. No validation or merge is claimed by this document.
