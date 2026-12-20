# EKTA APP ATLAS catalog and validation

The atlas stores separate JSONL collections for observations, application identities, claim evidence and repository resources. See `docs/APP_ATLAS/README.md`.

## Validate

Requires Python 3.10+ and `jsonschema`:

```bash
python -m pip install jsonschema
python scripts/app_atlas/validate_catalog.py
```

The validator checks JSON Schema conformance, unique IDs and cross-references between observations, applications, evidence and repository resources. It does not replace visual review, source verification or link checking.

## Detect icon slot candidates

Requires Pillow and NumPy:

```bash
python -m pip install pillow numpy
python scripts/app_atlas/detect_icon_slots.py \
  --source-dir docs/APP_ATLAS/assets/source \
  --output-dir docs/APP_ATLAS
```

The detector writes a candidate slot JSONL, a row-count report and image crops. It is a heuristic visual indexing aid, not OCR or app identity resolution. Review every generated crop before matching it to an application.

## Verify original source files

After the original ZIP and JPEGs are uploaded to `docs/APP_ATLAS/assets/source/`:

```bash
python -m pip install pillow
python scripts/app_atlas/verify_source_assets.py --source-dir docs/APP_ATLAS/assets/source
```

This checks archive integrity, exact byte sizes, SHA-256 values, image dimensions and ZIP-member order against the provenance manifest.
