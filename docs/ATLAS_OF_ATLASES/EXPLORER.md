# Atlas Explorer

## V0.2 capabilities
- Reads the canonical atlas, candidate and relation registries.
- Searches atlas names, aliases, IDs, summaries and UKA field IDs.
- Filters by lifecycle status.
- Shows canonical path, evidence, maturity dimensions and connected relations.
- Exports a complete JSON draft for offline review.

## Run locally

From the repository root:

```bash
python -m http.server 8000
```

Open `http://localhost:8000/apps/atlas-explorer/`.

A static server is recommended because browsers commonly restrict fetch requests from `file://` pages.

## Current limitations
- Read-only: export is a draft; it does not write to the canonical registry.
- Graph is currently a relationship list, not a force-directed visualization.
- No semantic/vector search or automatic atlas generation yet.
- No authentication or multi-user editing.
- Registry remains the source of truth; browser state is temporary.
