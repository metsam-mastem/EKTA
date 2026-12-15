# StickerForge × ImageForge Integration

StickerForge owns sticker-pack identity, imported source records, canonical sticker masters and platform/print exports. ImageForge owns reusable image transformations and future model adapters.

## Shared pipeline

    Source image → ImageForge treatment → Human visual review
                → StickerForge pack intake → canonical master
                → Telegram / WhatsApp interchange / social / print

## Contract

- ImageForge writes a derived image and reports source SHA-256 and transformation parameters.
- StickerForge imports the derived file as a new asset and records filename and provenance.
- Neither engine mutates the user's original source.
- Model-generated files must record model ID, exact weight revision, license, prompt/parameters, seed when available and source references.
- Rights/permission status is never inferred from successful processing.

## Current integration status

The tools interoperate through files and CLI commands. A shared job queue, common asset database, GUI workflow and agent orchestration are not implemented yet.
