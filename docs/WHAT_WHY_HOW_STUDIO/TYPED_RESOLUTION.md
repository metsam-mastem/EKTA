# Typed authority resolution

**Status:** IMPLEMENTED — read-only adapter, version 0.1.0

## Purpose

The studio can resolve an existing EKTA authority record by its established ID
without creating a second registry or promoting a working case into canonical
knowledge. The first adapter supports three concrete record families:

| Type | Existing authority | ID field |
|---|---|---|
| `source` | `SOURCE/registry/catalog.json` → `resources` | `id` |
| `evidence` | `docs/APP_ATLAS/catalog/evidence.jsonl` | `evidence_id` |
| `repository_resource` | `docs/APP_ATLAS/catalog/repository-resources.jsonl` | `resource_id` |

## Resolution result

Every response includes record type, canonical ID, status, match count,
optional source revision, authority path, SHA-256 digest and an exact locator.
JSONL records use a 1-based line locator; source catalog entries use a JSON
Pointer. A unique match returns the record payload.

Statuses are deliberately non-interchangeable:

- `RESOLVED`: exactly one record matched.
- `NOT_FOUND`: no record matched.
- `AMBIGUOUS`: multiple records matched; candidates are returned without
  selecting one arbitrarily.

The resolver does not infer semantic relations, verify the truth of claims,
check license validity, or decide whether a record should be accepted.
Repository revision is supplied by the caller; the file digest fingerprints
the actual authority bytes read. The adapter performs no network access and
no canonical writes.

## Run

```bash
python -m tools.what_why_how.resolve_authority --root . --type source --id pytorch --source-revision HEAD
python -m tools.what_why_how.resolve_authority --root . --type evidence --id EAA-EVD-000001
python -m tools.what_why_how.resolve_authority --root . --type repository_resource --id EAA-REPO-000001
```

## Validation

```bash
python -m unittest tests.test_what_why_how_resolver -v
```

Tests cover unique resolution, precise JSONL/JSON locators, missing IDs and
duplicate-ID ambiguity. The resolver is a bounded read adapter, not the
repository-wide Knowledge Intelligence runtime described in the proposed
architecture.
