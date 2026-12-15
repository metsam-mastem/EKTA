# Dropbox Knowledge Intake

**Subsystem:** VIA — Vision Intelligence Agent  
**Status:** PROPOSED — intake contract and processing design only  
**Version:** 0.1.0

This directory defines the Dropbox source-adapter boundary for authorized file discovery and knowledge extraction.

## Governing authorities

- VIA architecture, data model, security/privacy policy and media-asset schema.
- EKTA source/provenance, taxonomy, evidence, knowledge-intake and typed-graph authorities.
- Dropbox connector or local Dropbox API adapter as replaceable acquisition mechanisms.

This is not a second media archive, source registry, taxonomy, knowledge graph or agent runtime.

## Files

- DROPBOX_INTAKE_SPEC.md — processing, provenance, privacy, extraction and retention contract.
- schemas/dropbox-source-object.schema.json — private intake-manifest record schema.

## Storage boundary

Original bytes, personal filenames, EXIF, OCR/transcripts, per-file inventory and private annotations remain in user-controlled storage outside public Git. EKTA Git may contain this generic contract and separately reviewed, rights-cleared knowledge records. Never commit the user's Dropbox inventory or media to this repository.

## Implementation status

The schema and workflow are proposed. A local Dropbox acquisition worker, media extractors, persistence, search index, visual/audio analysis, deletion gate and end-to-end tests are NOT IMPLEMENTED / NOT RUN.
