# Instagram Content Intelligence (ICI)

Subsystem ID: EKTA-ICI  
Version: 0.1.0  
Status: IMPLEMENTED for URL intake and local manifests only. Media acquisition and multimodal analysis adapters remain NOT RUN / planned.

ICI provides a reusable, local-first workflow for registering Instagram URLs, tracking permitted acquisition attempts, attaching user-provided media, preserving provenance, and preparing an AI analysis handoff. It is an EKTA subsystem under projects; it does not create a separate repository or duplicate EKTA taxonomy.

## Scope

- Accept Instagram post, Reel, Story, profile, and share URLs.
- Normalize supported URLs and derive deterministic record IDs.
- Create local JSON intake manifests without network access.
- Track acquisition, analysis, rights, and asset states independently.
- Define replaceable adapters for official Meta interfaces, user-assisted browser capture, optional open-source extractors, and direct file upload.
- Prepare traceable evidence for ChatGPT or another multimodal model.

## Non-goals in v0.1

- No automated Instagram scraping or media download.
- No credential, cookie, or session-token storage.
- No bypass of authentication, access controls, rate limits, or private-account restrictions.
- No automated publishing, commenting, following, or account actions.
- No claim that a URL alone makes media available to ChatGPT.

## Quick start

From the EKTA repository root:

    python tools/instagram_content_intake.py 'https://www.instagram.com/p/SHORTCODE/'

The command writes .ekta/archive/instagram/<record-id>/record.json. To select another archive location:

    python tools/instagram_content_intake.py 'https://www.instagram.com/reel/SHORTCODE/' --archive-root ~/EKTA-DATA

This registers the link only. It does not fetch remote content.

## Documentation

- Architecture and acquisition routing: ARCHITECTURE.md
- Acquisition method assessment: ACQUISITION_METHODS.md
- User operating guide: USER_GUIDE.md
- Security, privacy, and rights controls: SECURITY_AND_RIGHTS.md
- Intake record schema: schemas/intake-record.schema.json

## Verification

Run:

    python -m pytest tests/test_instagram_content_intake.py -q

Status is limited to URL normalization and local manifest creation. External Instagram access, media extraction, OCR/ASR, and ChatGPT handoff have not been integration-tested.
