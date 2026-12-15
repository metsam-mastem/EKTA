# Asset manifest — Bottle-Cap Ecosystem Atlas

## Current generated poster
- Format: PNG
- Dimensions: 1312×1199 px
- Library archive: `/EKTA/REUSE_ENGINEERING/BOTTLE_CAP_ECOSYSTEM/bottle-cap-ecosystem-atlas-v2.png`
- The source PNG is preserved as the high-quality master in the ChatGPT Library.

## Repository packaging
- `scripts/build_poster.py` converts the source PNG to an optimized JPEG while preserving dimensions and reporting SHA-256.
- `POSTER_PROMPT.fa.md` preserves the generation brief for future regeneration.
- Intended Git asset path: `docs/REUSE_ENGINEERING/BOTTLE_CAP_ECOSYSTEM/assets/bottle-cap-ecosystem-atlas.jpg`.

## Transfer limitation
The available GitHub connector can create text files and Git blobs, but the current file-transfer interface does not expose a direct binary upload from the generated attachment. Therefore the PNG is safely archived in the Library and the repository contains the reproducible packaging script and prompt; the binary is not falsely marked as committed. A future GitHub binary upload can use the intended path above.
