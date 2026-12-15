# EKTA ImageForge — Offline Image Effects & Creative Engine

**Status:** IMPLEMENTED FOUNDATION v0.1; classical raster effects only.  
**Parent:** EKTA Creative Studio / CAEA.  
**Relationship:** Complements StickerForge; does not replace its pack, provenance or export contracts.

## Purpose

ImageForge is the reusable image-processing foundation for pixel-art conversion, stylized raster effects, asset preparation and future image-model adapters. The current CLI is local-first and makes no network requests.

## Implemented

- 8-bit and 16-bit-inspired pixelation with nearest-neighbor enlargement.
- Four-tone Game Boy-inspired palette.
- Monochrome, sepia, posterized and duotone treatments.
- Alpha preservation for PNG/WebP outputs.
- EXIF orientation normalization, decode validation and a 40-megapixel safety ceiling.
- Source SHA-256 provenance in the JSON report.
- Non-destructive output policy; originals are not overwritten by default.

## Quick start

Install Pillow from the existing StickerForge dependency file:

    python -m pip install -r tools/stickers/requirements.txt
    python tools/imageforge/imageforge.py --help
    python tools/imageforge/imageforge.py apply portrait.jpg output.png --preset pixel-8bit --pixel-size 8 --colors 32
    python tools/imageforge/imageforge.py apply portrait.jpg gameboy.png --preset gameboy
    python tools/imageforge/imageforge.py apply photo.png duotone.webp --preset duotone

Presets: pixel-8bit, pixel-16bit, gameboy, monochrome, sepia, poster, duotone.

## Explicit non-claims

This is a deterministic image-effects engine, not a generative AI model. Text-to-image, image-to-image diffusion, AI background removal, vector tracing, animation and sprite-sheet generation are not implemented in v0.1. They require separately tested adapters, model weights, hardware profiles and license review. The hosted image-generation service used in ChatGPT is not embedded or redistributed in this repository.

## Integration

- Sticker pack identity/import/export remains owned by StickerForge.
- Creative practice and rights remain governed by CAEA.
- Creative project metadata remains owned by the existing Creative Studio store.
- Future model adapters must use Plugin Orchestration security and permission boundaries.
