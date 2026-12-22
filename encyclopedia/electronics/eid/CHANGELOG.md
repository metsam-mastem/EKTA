# EID Changelog

## 0.2.0-dev.1 — 2026-12-02

### Added
- Read-only EID case repository with JSON Schema validation and referential-integrity checks.
- Machine-readable schemas for case, component identity, manufacturer marking, datasheet document and package geometry records.
- Component-class and package-family taxonomy registries with runtime validation.
- Read-only API endpoints for EID cases and taxonomies.
- Browser workbench at `/eid`, linked from the main EKTA explorer.
- Deterministic CLI validator `python tools/validate_eid.py`.
- Search indexing for canonical encyclopedia content.
- Structured EID-CASE-0001 pilot record and sourced 7N60C candidate research.

### Safety and integrity
- No API can automatically promote identity to VERIFIED.
- VERIFIED component records require exact MPN, datasheet and package evidence.
- Case validation checks duplicate IDs and dangling evidence/source references.
- Electrical test automation, OCR and automatic datasheet extraction are not implemented.
- EID-CASE-0001 remains AMBIGUOUS; candidate datasheets are not assigned to the physical sample.
