# Source Evidence Manifest

Generated during EKTA APP ATLAS intake on 2026-12-20. SHA-256 values were computed from the extracted original image files and source ZIP in the active runtime.

| Evidence ID | File | Bytes (approx.) | Dimensions | SHA-256 |
|---|---|---:|---:|---|
| APP-SRC-000 | `apssss.zip` | 16 MiB | ZIP archive | `c1558caf0730925d516a1ef23167507f4373c75c778d555fa0afae831c618d79` |
| APP-SRC-001 | `screen_1.jpg` | 3.1 MiB | 1220 × 16285 | `2aad63b23dba1abd00a8c8519c9e0ff88523f54886fa5ff2c92567181b4e8c39` |
| APP-SRC-002 | `screen_2.jpg` | 4.1 MiB | 1220 × 22114 | `52c03415999e2f3ceb7735eea819f50342b952fb00da2646f30b821c88605971` |
| APP-SRC-003 | `screen_3.jpg` | 4.1 MiB | 1220 × 21942 | `91a33068d525f5bf1c42fdd5597d5f7d69b2a5c8978a03d974ef2610a8816b4e` |
| APP-SRC-004 | `screen_4.jpg` | 4.1 MiB | 1220 × 22051 | `eb03b54cafa564d6b4656c3ebe9cc4a3c6704daacc7ad7310b2bcc4848fd18b7` |

**Repository asset status:** the source ZIP and four JPEGs are available in the conversation working environment and have been hashed, but have **not yet been uploaded as binary objects to GitHub**. This manifest records provenance; it is not proof of repository storage. Upload must be performed as binary Git blobs or via Git LFS/release assets, then verified by fetching the resulting paths and comparing hashes.

**Recommended repository paths:**
- `docs/APP_ATLAS/assets/source/apssss.zip`
- `docs/APP_ATLAS/assets/source/screen_1.jpg`
- `docs/APP_ATLAS/assets/source/screen_2.jpg`
- `docs/APP_ATLAS/assets/source/screen_3.jpg`
- `docs/APP_ATLAS/assets/source/screen_4.jpg`

The four screenshots total approximately 15.4 MiB; the ZIP is approximately 16 MiB. Prefer Git LFS or a GitHub Release asset for the archive if repository policy permits, and keep only hashes and provenance metadata in ordinary Git if that is the established storage policy.

## Reconciliation note — 2026-12-20

The original SHA-256 values were independently recomputed from the active extracted files and match the values above. Exact byte sizes are:
- ZIP: 15,827,230 bytes.
- screen_1.jpg: 3,159,793 bytes.
- screen_2.jpg: 4,226,070 bytes.
- screen_3.jpg: 4,215,078 bytes.
- screen_4.jpg: 4,230,667 bytes.

A segmented OCR/visual review identified an important sequence detail: although the supplied filenames are numbered 1–4, the alphabetical reading progression is likely 4 → 3 → 2 → 1 (A–C → C–L → L–R → R–Z/numeric). Keep both order fields. The original source filenames and checksums remain unchanged.

**Binary upload status remains pending.** No GitHub path is to be described as containing these source bytes until a raw download is fetched and its SHA-256 matches this manifest.

## Icon-grid reconciliation — 2026-12-20

A horizontal pixel-projection pass produced a separate coordinate candidate ledger:
- APP-SRC-001: 45 candidate rows × 4 columns = 180 slots.
- APP-SRC-002: 62 candidate rows × 4 columns = 248 slots.
- APP-SRC-003: 62 candidate rows × 4 columns = 248 slots.
- APP-SRC-004: 62 candidate rows × 4 columns = 248 slots.
- Total: 924 candidate icon slots.

The label ledger currently contains 832 candidate observations, producing a 92-slot reconciliation difference. This difference is **not** a certified count of missing applications: row detection can include false positives, partial rows or launcher UI, and some labels may represent folders or duplicate shortcuts. Every coordinate crop must be visually checked.

The coordinate records are stored in `catalog/icon-slots.jsonl`; the detector source is `scripts/app_atlas/detect_icon_slots.py`; the review method is documented in `ICON_SLOT_AUDIT.md`. Crop paths are planned paths until the image crops are generated and uploaded.
