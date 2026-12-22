# ADR-0002 — Read-Only EID Runtime and Canonical Record Boundaries

**Status:** ACCEPTED FOR 0.2.0-dev.1  
**Date:** 2026-12-02  
**Decision owner:** EKTA maintainers

## Context
EID requires a usable technician-facing workflow while protecting EKTA's canonical knowledge and preventing search results or model hypotheses from silently becoming verified identities.

## Decision
1. Git-native Markdown and JSON remain the authoritative source of truth.
2. Markdown case files preserve the human-readable investigation narrative; JSON case files provide the machine-readable record.
3. The first runtime is read-only. It exposes case listing/detail, component/package taxonomy and search; no API writes to canonical records.
4. EID schemas are validated with JSON Schema Draft 2020-12. Runtime startup rejects invalid canonical records, duplicate IDs and dangling evidence/source references.
5. The CLI validator and GitHub Actions are the deterministic quality gates.
6. VERIFIED is an explicit adjudication state with required manufacturer, exact MPN, package, manufacturer datasheet source and a matching verified candidate. The system never promotes a record automatically.
7. Identity, authenticity, physical condition and application suitability remain independent dimensions.

## Consequences
- The browser workbench can safely display canonical records without introducing a database or write surface.
- Changes are reviewed through Git diffs and pull requests.
- A future write workflow must use staged drafts, validation, reviewer approval and explicit publication.
- OCR, PDF extraction, external manufacturer search, electrical test automation and benchmark scoring remain separate future capabilities.

## Rejected alternatives
- Directly writing from the browser into canonical files: rejected due to insufficient review and provenance controls.
- Treating OCR/search top result as a verified identity: rejected due to false-positive risk.
- Introducing a database as the primary source of truth: deferred until repository scale and query requirements justify it.
