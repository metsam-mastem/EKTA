# Existing Authority Read-only Integration

**Status:** Implemented as a local structural audit adapter; no runtime service integration is claimed.

## Why this adapter exists

EKTA already has multiple authorities and projections. This adapter deliberately reads those existing records rather than creating a parallel registry:

- `SOURCE/registry/catalog.json` — source-resource catalog.
- `SOURCE/registry/resource-registry.snapshot.json` — derived resource-registry projection.
- `config/delivery/delivery-registry.json` — delivery classes and profiles.
- `docs/APP_ATLAS/catalog/evidence.jsonl` — APP ATLAS evidence records.
- `docs/APP_ATLAS/catalog/repository-resources.jsonl` — repository resources and their evidence references.

The Knowledge Intelligence architecture remains a proposed generalized retrieval architecture. The adapter does not pretend that its RAG/MCP runtime is already implemented.

## Run

```bash
python -m tools.what_why_how.audit_existing_authorities --root . --source-revision <git-commit>
```

Write a portable report outside canonical registries:

```bash
python -m tools.what_why_how.audit_existing_authorities --root . --output build/wwh/authority-audit.json
```

## Current checks

1. Unique IDs in the source catalog.
2. Unique IDs in APP ATLAS evidence.
3. Unique IDs in APP ATLAS repository resources.
4. Every repository-resource evidence reference resolves to an evidence record.
5. Delivery profiles exist.
6. Delivery artifact classes exist.

The report includes byte counts and SHA-256 digests for every inspected file, record counts, findings and explicit limitations.

## Security and authority boundary

- Read-only with respect to canonical sources.
- No network calls, model calls, index writes or canonical promotion.
- A matching evidence ID proves only that a referenced record exists; it does not prove that the claim is true or that the source remains current.
- A clean structural audit does not certify licensing, security, source freshness, runtime readiness or offline completeness.
- The snapshot is a projection; its listed source authorities remain authoritative.

## Next increment

Add typed read-only resolvers for concept IDs and source/evidence locators only after the actual canonical schemas and resolver interfaces are pinned. Then connect those resolvers through the Knowledge Intelligence service boundary, not by reading repository files ad hoc from the UI.
