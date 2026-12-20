# YEKSOO Traceability Coverage Audit

**Document ID:** YEE-TRACEABILITY-0001  
**Version:** 0.1.0  
**Status:** PARTIAL IMPLEMENTATION

## Purpose

Measure the integrity and coverage of typed claim, source, evidence and traceability-link records without replacing EKTA's canonical schemas or allocating new identifiers.

## Canonical collection manifest

`config/traceability-collections.yml` is a locator and status manifest, not a second data registry. It declares the existing source and claim collections and their existing schemas:

- Claims: `data/inventions/claim-register.json` validated by `schemas/claim.schema.json`.
- Sources: `data/inventions/source-register.json` validated by `schemas/source-record.schema.json`.
- Evidence: typed `EKTA-EVT` collection is currently `NOT_REGISTERED`; legacy indexes are recorded but are not promoted to typed evidence records.
- Traceability links: typed `EKTA-TRC` collection is currently `NOT_REGISTERED`.

## Audit behavior

1. Resolve an immutable Git revision and load the manifest, schemas and record collections from that exact revision.
2. Reject absolute paths, parent traversal and ambiguous manifest paths.
3. Validate the manifest and each registered record collection using Draft 2020-12 JSON Schema.
4. Detect duplicate record IDs across all registered collections.
5. Resolve each claim's `source_ids` and each source's `claims_supported`.
6. Check reciprocal source/claim declarations in both directions.
7. Check evidence references only when the typed evidence collection is registered; otherwise report them as unverifiable, not resolved.
8. Require typed evidence for claims marked VERIFIED, IMPLEMENTED or VALIDATED.
9. Count sources without any resolvable claim.
10. Emit deterministic JSON/Markdown and preserve all findings for review.

## Status semantics

- `PASS`: all manifest-declared typed collections are registered, valid and referentially consistent.
- `PARTIAL`: no blocking integrity error exists, but one or more typed collections are not registered or references remain unverifiable.
- `FAIL`: schema errors, duplicate IDs, unresolved references, reciprocal mismatches, missing mature-claim evidence or unsafe collection paths exist.

A PARTIAL report is not a claim that the system is complete. A legacy evidence index is not equivalent to a typed evidence record.

## Usage

```bash
python tools/audit_traceability_coverage.py --revision HEAD --format markdown
python tools/audit_traceability_coverage.py --revision HEAD --format json --output build/traceability-coverage.json
```

The tool reads Git objects at the selected revision. It does not modify records, allocate IDs, promote claims, infer truth or write outside the ignored repository-local `build/` directory.

## Current baseline interpretation

The registered invention collection contains six claims and six source records. Their source/claim relationships are intended to be reciprocal. All six claims currently have empty typed evidence references and are marked RESEARCHED. The typed evidence and traceability-link collections are not registered in the manifest. The existing `docs/EVIDENCE_INDEX.md` and commercialization evidence CSV are retained as legacy references, not treated as records conforming to `schemas/evidence.schema.json`.

## Acceptance criteria

- The manifest and report validate against their versioned schemas.
- All collection paths are repository-contained and revision-bound.
- Existing records validate against their canonical schemas.
- Duplicate IDs and unresolved/reciprocal references are detected.
- Mature claims cannot pass without typed evidence.
- Missing typed collections remain explicitly NOT_REGISTERED.
- The report is deterministic and CI-generated.
- No existing IDs, claims, sources or legacy evidence references are changed.
