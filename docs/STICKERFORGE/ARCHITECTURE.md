# StickerForge Architecture

## Pipeline

`Input → Inspect → Provenance → Normalize → Compose → Validate → Export → Human review → Publish`

### Core data contract

Each pack has `pack.json` with schema version, name, author, license, language and a `stickers[]` collection. Each sticker has a stable slug, title, relative source path, MIME type and provenance record (original filename, creator, permission, notes).

### Modules and future adapters

| Module | Responsibility | Status |
|---|---|---|
| Pack manifest | Identity, metadata, source registry | Implemented |
| Raster importer | Safe decode, EXIF orientation, copy into pack | Implemented |
| Normalizer | Transparent 512×512 contain-fit PNG master | Implemented |
| Telegram exporter | Static PNG interchange output | Implemented |
| WhatsApp exporter | WebP + descriptive manifest | Implemented; app integration absent |
| Social exporter | Named pixel-size presets | Implemented |
| Print exporter | A4 PDF contact sheet | Implemented |
| SVG authoring | Hand-authored vector source | Existing pack |
| AI generation adapter | Local/remote model interface | Planned |
| Vision/image-reference adapter | Caption, style/mood extraction, composition guidance | Planned |
| Background segmentation | Local model adapter, human mask review | Planned |
| Vector tracing | Raster-to-SVG adapter | Planned |
| Agent planner | Turn brief into style bible, character sheet, variants and QA tasks | Planned |
| Queue worker | Batch jobs, retries, status and artifact retention | Planned |
| Telegram bot | User-facing intake and pack delivery | Planned |
| Android/iOS keyboard | Platform-specific app/extension | Planned |

## Agent and worker contract

Agents must emit a proposed brief, asset manifest, provenance, prompt/negative constraints, target presets and QA checklist. They cannot publish externally, overwrite source assets, or mark rights as cleared without explicit human evidence. Workers operate on isolated job directories, validate MIME/size/dimensions, write deterministic outputs and return a build report. Retry only transient failures; never retry invalid input indefinitely.

## Security

Treat image metadata and filenames as untrusted. Do not execute embedded scripts, SVG foreign objects, macros or uploaded code. SVG sanitization is required before rendering untrusted SVG. Limit file size, pixel count and archive expansion. Keep API tokens outside the repository and logs. No current network code is used by the CLI.

## Quality gates

- Stable unique IDs and valid source paths.
- Image decode succeeds; minimum dimensions.
- Transparent 512×512 masters; no cropping during normalization.
- WhatsApp-oriented WebP size warning at 100 KB.
- Visual QA for halos, clipped outlines, legibility and color contrast.
- Verify platform rules at release time.
- Provenance/permission review before public distribution.
