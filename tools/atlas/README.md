# Atlas Registry Tools

All tools use the Python standard library and work offline.

## Validate registries

From the repository root:

```bash
python tools/atlas/validate_registry.py
```

The validator checks JSON parsing, stable ID formats, uniqueness, required fields, lifecycle/maturity vocabulary, UKA references, relation endpoints and local canonical paths. Missing local paths are warnings; malformed data is an error.

## Atlas Explorer

Open `apps/atlas-explorer/index.html` in a modern browser. It loads the registry JSON files relative to the repository root. For browsers that block local JSON fetches, run a local static server:

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000/apps/atlas-explorer/`.

The explorer is read-only in V0.2. Export produces a JSON draft for review; it does not silently mutate canonical registries.
