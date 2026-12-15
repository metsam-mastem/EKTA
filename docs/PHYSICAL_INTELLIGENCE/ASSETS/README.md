# Physical Intelligence — Source Asset Vault

This directory defines the canonical intake and preservation policy for source media used by Physical Intelligence case studies. The manifest is metadata; a binary is archived only after strict byte verification.

## Preservation rules

1. Original user-supplied media is immutable. Never crop, recompress, rotate, annotate, denoise, or rename the only original.
2. Keep the original filename, byte size, dimensions, media type, SHA-256, intake date, and case association.
3. Derivatives belong in a separate `derived/` directory and must record the parent asset hash and exact transformation.
4. Generated posters and diagrams are derivatives, not evidence of component identity or circuit topology.
5. Every visual claim must point to an asset ID and, where possible, a region/coordinate annotation.
6. No source media may be replaced by a thumbnail or contact sheet.
7. Do not store third-party copyrighted datasheets, videos, product images, or model weights unless redistribution rights and license are verified. Prefer URLs, bibliographic metadata, and license records.

## AU1210 V3 source media inventory

The six files below were recorded from the originating conversation's mounted-file workspace with dimensions and SHA-256 metadata. **The binary originals are not yet committed to this repository.** This change carries the metadata and verifier only; no binary upload is claimed. The exact source filenames, dimensions, sizes and hashes remain pending byte verification against the actual files.

See [asset-manifest.json](asset-manifest.json).

## Expected repository layout

```text
docs/PHYSICAL_INTELLIGENCE/ASSETS/
  README.md
  asset-manifest.json
  verify_manifest.py
  originals/
    AU1210-V3/
      IMG_..._front.jpg
      IMG_..._back.jpg
      ...
  derived/
    AU1210-V3/
      contact-sheet.jpg
      annotated-front.png
      annotated-back.png
      poster.png
```

The `originals/` directory must contain byte-identical copies. Keep the uploaded filename in the manifest even if a canonical storage filename is assigned.

## Intake completion procedure

1. Copy the original files into `originals/AU1210-V3/` without opening/saving them in an editor.
2. Run `python docs/PHYSICAL_INTELLIGENCE/ASSETS/verify_manifest.py --root .` (strict mode; every binary must exist and match). For metadata-only CI, run `python docs/PHYSICAL_INTELLIGENCE/ASSETS/verify_manifest.py --root . --metadata-only`.
3. Resolve every `missing` or `hash_mismatch` result before marking an asset archived.
4. Commit originals and manifest together in one PR; review binary diffs by hash and dimensions.
5. Store videos with original container/codec and record duration, frame rate, dimensions, and SHA-256. No video was present in the currently inspected mounted files.

## Evidence boundary

The photos support visible observations only. They do not prove the manufacturer, exact board model, mains isolation, LED series/parallel topology, capacitor rating, operating voltage, or safe handling procedure. The generated poster is illustrative and must not be used as an engineering source.
