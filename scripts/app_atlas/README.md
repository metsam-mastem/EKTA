# EKTA APP ATLAS catalog and validation

The atlas stores separate JSONL collections for observations, application identities, claim evidence and repository resources. See `docs/APP_ATLAS/README.md`.

## Validate

Requires Python 3.10+ and `jsonschema`:

```bash
python -m pip install jsonschema
python scripts/app_atlas/validate_catalog.py
```

The validator checks JSON Schema conformance, unique IDs and cross-references between observations, applications, evidence and repository resources. It does not replace visual review, source verification or link checking.
