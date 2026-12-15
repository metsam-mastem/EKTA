# ImageForge Workflows and Preset Catalogue

## Workflow templates

| ID | Purpose | Steps | Output |
|---|---|---|---|
| IMG-WF-001 | Photo to 8-bit portrait | Inspect → pixelate → palette reduction → review | PNG/WebP |
| IMG-WF-002 | Photo to handheld-console palette | Normalize → four-tone palette → nearest-neighbor scale → review | PNG |
| IMG-WF-003 | Image to sticker-ready source | Inspect → alpha/background review → treatment → StickerForge intake | Transparent raster |
| IMG-WF-004 | Brand/social asset | Normalize → preset → composition in StickerForge | Social PNG |
| IMG-WF-005 | Print preparation | Preserve source → compose → color-managed proof → print export | PDF/PNG |
| IMG-WF-006 | AI concept generation | Brief → model/license selection → local model adapter → seed/parameters record → review | Model-dependent |
| IMG-WF-007 | Sprite production | Character brief → grid/frame plan → frame generation → consistency review → atlas | PNG atlas/GIF |
| IMG-WF-008 | Vector asset | Shape specification → SVG source → sanitize → render preview → inspect | SVG/PNG |

These are workflow specifications; they do not imply that every adapter is available.

## Implemented presets

| Preset | Intent | Parameters |
|---|---|---|
| pixel-8bit | Chunky retro pixel art, reduced palette | pixel-size, colors, dither |
| pixel-16bit | Finer pixel clusters and more tonal detail | pixel-size, colors, dither |
| gameboy | Four-tone green handheld-console look | pixel-size |
| monochrome | Grayscale image | none |
| sepia | Warm archival tone | none |
| poster | Reduced color count | colors, dither |
| duotone | Navy-to-amber mapping | none |

## Future agent roles

Image Director converts a brief into a structured plan: subject, composition, style, palette, aspect ratio, target format, source/rights status, model requirements and QA checklist. Style Specialist proposes variants; Production Worker executes approved local steps; QA checks dimensions, alpha, palette and artifacts. Human approval remains mandatory for rights-sensitive or public release actions.

Agents must not invent source permissions, overwrite originals, fetch model weights or publish externally.

## Output-format matrix

- Raster: PNG, JPEG, WebP.
- Vector: SVG source and sanitized SVG rendering are planned.
- Print: PDF via StickerForge's existing exporter.
- Game assets: sprite atlas, tile set and animation strips are planned.
- Interchange: OpenRaster and layered project interchange are research items.

## QA checklist

- [ ] Source and rights/provenance recorded.
- [ ] Dimensions and pixel count within limits.
- [ ] Original preserved; output path distinct.
- [ ] Transparency and edge halos reviewed.
- [ ] Pixel scale and palette are intentional.
- [ ] Output opens in an independent viewer.
- [ ] Platform/print specification checked.
- [ ] Human approval recorded before publication.
