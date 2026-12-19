# FontLab Offline and Hybrid Synchronization

**Document ID:** EKTA-FL-OPS-0001  
**Status:** PROPOSED — policy baseline

## 1. Operating modes

- **Online discovery:** query upstream metadata, releases, standards and research.
- **Controlled intake:** download or clone a selected source only after scope and rights review.
- **Offline operation:** inventory, inspect, build, test and browse already acquired material without network access.
- **Synchronization:** compare upstream revisions and explicitly approve updates.

Internet access is not a runtime dependency.

## 2. Source acquisition policy

For every upstream record preserve:
- canonical URL and host;
- repository name and owner;
- exact commit SHA or immutable release tag;
- retrieval timestamp;
- license file path and content hash;
- upstream notices and attribution;
- archive / asset hashes;
- local storage path;
- update policy and status.

Prefer shallow clone for initial source inspection. Use sparse checkout or selected release assets for large collections. Full Git history is optional and justified only when history is needed. Never mirror an entire font corpus by default.

## 3. Integrity

- Compute SHA-256 for each acquired artifact.
- Keep original bytes unchanged.
- Verify archive paths before extraction; reject path traversal and unexpected links.
- Do not run scripts from imported repositories automatically.
- Record source and tool versions.
- Preserve previous versions; updates must not silently overwrite an artifact.

## 4. Offline bundle

A portable FontLab bundle should include:
- EKTA FontLab code and documentation;
- pinned Python runtime / wheelhouse or reproducible install lock;
- required engine binaries and their licenses;
- curated font assets with their own license notices;
- SQLite database snapshot or rebuild instructions;
- source registry and integrity manifest;
- sample fixtures and test reports.

## 5. Storage layout

```text
EKTA_DATA/fontlab/
├── sources/       # pinned source checkouts
├── assets/        # licensed font binaries and source archives
├── projects/      # UFO / Designspace authoring projects
├── builds/        # generated OTF / TTF / WOFF2
├── previews/      # rendered specimens
├── reports/       # QA and inventory reports
├── cache/         # disposable
└── db/            # rebuildable SQLite indexes
```

Do not commit caches, temporary files, or large generated font binaries to the main EKTA Git history unless a reviewed repository policy explicitly permits them.
