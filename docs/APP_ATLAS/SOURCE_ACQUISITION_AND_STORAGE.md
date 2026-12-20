# Source Acquisition and Storage Plan

**Document ID:** EAA-DOC-ASSETS-001  
**Status:** preparation complete; binary repository upload pending.

## 1. Original source set

The user supplied `apssss.zip` containing four original JPEG screenshots. The extracted originals are:
- `screen_1.jpg` — 1220 × 16285
- `screen_2.jpg` — 1220 × 22114
- `screen_3.jpg` — 1220 × 21942
- `screen_4.jpg` — 1220 × 22051

The ZIP and image SHA-256 values are maintained in `SOURCE_EVIDENCE_MANIFEST.md`.

## 2. Canonical repository layout

```text
docs/APP_ATLAS/
├── README.md
├── SOURCE_EVIDENCE_MANIFEST.md
├── SOURCE_EXTRACTION_REGISTER.md
├── PROVISIONAL_CATEGORY_INDEX.md
├── RESEARCH_PROTOCOL.md
├── SOURCE_ACQUISITION_AND_STORAGE.md
├── DATA_MODEL_AND_GLOSSARY.md
├── RESEARCH_BACKLOG.md
├── assets/
│   ├── source/
│   │   ├── apssss.zip
│   │   ├── screen_1.jpg
│   │   ├── screen_2.jpg
│   │   ├── screen_3.jpg
│   │   └── screen_4.jpg
│   ├── crops/
│   └── contact-sheets/
├── catalog/
│   ├── candidate-observations.jsonl
│   ├── applications.jsonl
│   └── evidence.jsonl
└── reports/
    ├── duplicate-review.md
    ├── unresolved-identities.md
    └── coverage-report.md

schemas/
└── app-atlas-record.schema.json
```

## 3. Storage decision

Keep human-readable Markdown, JSON, JSONL, CSV and schema files in ordinary Git. Store original image binaries using one of:
1. Git LFS, if the EKTA repository already uses and maintains it;
2. GitHub Release assets, if the project prefers immutable source bundles outside normal Git history;
3. ordinary Git blobs only if repository policy and size constraints explicitly permit it.

Do not store Base64 text as a substitute for the original JPEG files. It increases size, breaks normal image previews and complicates integrity checks.

## 4. Binary upload transaction

The GitHub Git Database API supports the sequence:
1. create binary blob with `encoding: base64`;
2. create a tree referencing the blob SHA and exact path;
3. create a commit whose parent is the current atlas branch head;
4. update the branch reference using the expected previous SHA;
5. fetch the committed file and recompute SHA-256 to verify byte identity.

For Git LFS, commit pointer files and upload the actual LFS objects through a compatible Git LFS client. A normal Git blob containing an LFS pointer is not proof that the image payload exists.

## 5. Current limitation

The current GitHub connector can write UTF-8 text files and Git objects, but the available in-chat file-writing path has not transferred the local JPEG/ZIP byte streams into the GitHub binary upload API. Therefore the source files remain in the conversation working environment. The manifest records their hashes, not repository storage. This must remain explicitly marked pending until a fetch-and-hash verification succeeds.

## 6. Verification after upload

Run `python -m pip install pillow` and `python scripts/app_atlas/verify_source_assets.py --source-dir docs/APP_ATLAS/assets/source`. The verifier checks the ZIP and four JPEG SHA-256 values, byte sizes, dimensions, archive CRC and member-to-extracted-image order.

For every asset:
- compare file size;
- compare SHA-256;
- confirm repository path and branch/tag;
- confirm raw download works;
- open each JPEG from the repository;
- verify ZIP contents and extracted image hashes;
- update the manifest with commit SHA and verified storage status.

## 7. Reproducible local upload (maintainer-side fallback)

If a local Git checkout is available, the maintainer can upload the exact originals without re-encoding:

```bash
git lfs install
git lfs track "docs/APP_ATLAS/assets/source/*.jpg"
git lfs track "docs/APP_ATLAS/assets/source/*.zip"
mkdir -p docs/APP_ATLAS/assets/source
cp apssss.zip docs/APP_ATLAS/assets/source/
cp screen_*.jpg docs/APP_ATLAS/assets/source/
git add .gitattributes docs/APP_ATLAS/assets/source
git commit -m "assets(app-atlas): add original screenshot evidence"
git push origin feat/app-atlas-inventory-2026-12-20
```

Use this only if Git LFS is configured for EKTA and the user/maintainer has access to the original files. Verify the pushed LFS objects from a clean clone before marking them stored.
