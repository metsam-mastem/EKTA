# PowerBox P30 — Visual Asset Manifest

| Asset ID | Asset | Provenance | Repository status | Engineering authority |
|---|---|---|---|---|
| AST-P30-001 | User's original food-container photograph | User upload in conversation, 2026-12-15 | Binary not uploaded; pending byte-identical ingestion | Reference for appearance only; measurements supplied separately by user |
| AST-P30-002 | Initial concept render | Assistant-generated image, 2026-12-15 | Binary not uploaded; pending ingestion | Non-dimensional concept art |
| AST-P30-003 | Exploded-view infographic | Assistant-generated image, 2026-12-15 | Binary not uploaded; pending ingestion | Visual derivative; not a manufacturing drawing |
| AST-P30-004 | p30-exploded.svg | Original vector schematic authored for this repository | Included in repository | Illustrative layout only; dimensions are labeled as proposals |
| AST-P30-005 | p30-layout.svg | Original vector schematic authored for this repository | Included in repository | Illustrative layout only; no final cut dimensions |

## Binary ingestion protocol

When the original image files are available through a supported Git LFS or repository upload workflow:
1. Preserve original bytes; do not resize, recompress or crop.
2. Record filename, MIME type, dimensions, byte size and SHA-256.
3. Record uploader/source and date.
4. Keep derivatives in a separate path from originals.
5. Update this manifest only after the binary is present and hash-verified.

No binary original is claimed to be present in this revision.
