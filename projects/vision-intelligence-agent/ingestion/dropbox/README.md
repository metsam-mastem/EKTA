# Dropbox Knowledge Intake

**Subsystem:** VIA — Vision Intelligence Agent  
**Status:** METADATA WORKER IMPLEMENTED — live Dropbox acquisition NOT RUN  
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
- [Runtime worker](../../../../runtime/ekta_runtime/dropbox_intake.py) — resumable metadata-only Dropbox inventory worker.
- [Worker tests](../../../../tests/test_via_dropbox_intake.py) — fixture tests for schema conformity, pagination resume and private JSONL export.
- [Schema tests](../../../../tests/test_via_dropbox_schema.py) — manifest contract tests.

## Storage boundary

Original bytes, personal filenames, EXIF, OCR/transcripts, per-file inventory and private annotations remain in user-controlled storage outside public Git. EKTA Git may contain this generic contract and separately reviewed, rights-cleared knowledge records. Never commit the user's Dropbox inventory or media to this repository.

## Implementation status

The metadata-only local inventory worker, manifest schema and fixture tests are implemented on the feature branch. Exact-head CI is pending for current-main PR #280; do not treat the older Draft #241 run as validation of the current branch. Live Dropbox access, binary acquisition, media extractors, search index, visual/audio analysis and deletion gate remain NOT RUN or NOT IMPLEMENTED.

## Local inventory worker

The worker uses only Python's standard library plus the repository's existing runtime dependencies. It reads Dropbox metadata and writes the private inventory to SQLite; it does not download file bytes or perform OCR, transcription, or model analysis.

1. Create a Dropbox developer app with the minimum `files.metadata.read` scope for inventory-only access.
2. Generate an access token locally. Do not paste it into ChatGPT, source files, shell scripts, logs, or Git.
3. In a local shell, enter the token without echoing it:

```bash
read -rsp "Dropbox access token: " DROPBOX_ACCESS_TOKEN
echo
export DROPBOX_ACCESS_TOKEN
```

4. Install EKTA runtime in the local checkout and run a bounded first scan:

```bash
python -m pip install -e .
python -m ekta_runtime.dropbox_intake --max-pages 3 --export "$HOME/ekta-private/dropbox-manifest.jsonl"
```

5. Run the same command without `--max-pages` to continue from the saved cursor until Dropbox reports completion. The default SQLite store is `~/.local/share/ekta/dropbox-intake.sqlite3`. Use `--restart` only when a new full snapshot is intended. Restarting resets the scan cursor but does not erase previously stored object rows; use a new `--db` path for an isolated clean snapshot. The default store is cumulative and updates records by stable Dropbox file identity.

The worker exits with code 2 for a partial scan and 3 for a blocked API request. It never writes the manifest into the repository. A short-lived token may expire; obtain a new token locally and rerun to resume from the stored cursor.

## Current implementation boundary

- Metadata inventory, cursor persistence, deterministic intake IDs, local SQLite storage, and JSONL export: implemented; fixture tests added.
- Live Dropbox scan through this new worker: not run; requires a locally provisioned token.
- Content acquisition, SHA-256 verification, OCR/VLM, video frames, ASR, classification and knowledge graph creation: not implemented by this worker.
- Deletion eligibility: not evaluated; default retention is `RETAIN`.
