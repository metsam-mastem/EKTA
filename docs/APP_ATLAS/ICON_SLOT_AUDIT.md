# Icon Slot Audit and Reconciliation

**Status:** candidate coordinate map generated; visual confirmation pending.

## Why this audit was added

The first label register contains 832 candidate observations. A separate pixel-projection pass over the four full-resolution images detects a larger grid of potential app cells. This exposes a possible omission class that a text-only OCR pass cannot catch: icons with unreadable, clipped or missed labels.

## Current candidate grid

| Source | Candidate rows | Candidate icon slots | Label observations | Difference |
|---|---:|---:|---:|---:|
| APP-SRC-001 | 45 | 180 | 172 | 8 |
| APP-SRC-002 | 62 | 248 | 211 | 37 |
| APP-SRC-003 | 62 | 248 | 202 | 46 |
| APP-SRC-004 | 62 | 248 | 247 | 1 |
| **Total** | **231** | **924** | **832** | **92** |

The 92-slot difference is a **reconciliation queue**, not a certified count of missing apps. The projection algorithm may include false positives, partial rows, category headers or unusual icon layouts. Conversely, dark icons may be missed. Each slot must be checked against its crop.

## Reproducible extraction

After original images are stored under `docs/APP_ATLAS/assets/source/`:

```bash
python -m pip install pillow numpy
python scripts/app_atlas/detect_icon_slots.py \
  --source-dir docs/APP_ATLAS/assets/source \
  --output-dir docs/APP_ATLAS
```

The script generates:
- `docs/APP_ATLAS/icon-slots.jsonl` — coordinate-indexed slot candidates;
- `docs/APP_ATLAS/assets/crops/APP-SRC-NNN/` — icon-plus-label crops;
- `docs/APP_ATLAS/slot-detection-report.json` — row and slot counts.

The committed `catalog/icon-slots.jsonl` is the current coordinate candidate index. Its crop paths are planned paths; no crop binary is claimed to be present in GitHub until uploaded and verified.

## Matching policy

1. Inspect the crop and mark the slot as app icon, folder, header, shortcut, blank or unresolved.
2. Match a visible label to an observation only when the crop supports it.
3. Preserve multiple observations if the same label appears in separate slots.
4. Record OCR errors as corrections; never silently overwrite raw labels.
5. Assign an application identity only after official publisher/package evidence is available.
6. Reconcile the slot total against the visible icon count before publishing a final unique-app count.

## Important implementation detail

The inferred alphabetical order remains screen 4 → screen 3 → screen 2 → screen 1. The source filenames and supplied order remain unchanged.
