# Instagram Content Intelligence (ICI)

Subsystem ID: EKTA-ICI  
Version: 0.5.0  
Status: IMPLEMENTED — URL intake, guarded local acquisition, local MCP and Android PWA URL/media Share Target; physical-device acceptance and live Instagram acquisition remain NOT RUN.

ICI is a local-first ingestion and evidence-management subsystem under EKTA. It registers Instagram URLs, optionally acquires eligible post/Reel media through explicitly enabled external extractors, preserves provenance and hashes, and exposes media to compatible local multimodal agents through MCP. It does not create a separate repository or duplicate EKTA taxonomy.

## Implemented capabilities

- HTTPS Instagram URL validation and canonicalization.
- Deterministic, idempotent local intake records.
- Best-effort acquisition for individual post and Reel URLs through optional `gallery-dl` and `yt-dlp` executables.
- Separate rights approval and unofficial-extractor opt-in gates.
- Local media archive, file-count/byte quotas, MIME filtering, SHA-256 asset identities and acquisition manifest.
- Optional stdio MCP server with URL registration, record inspection, acquisition, image return, bounded video-frame extraction and AI handoff tools.
- Portable Agent Skill at `skills/instagram-content-ingestion/SKILL.md`.
- Android-installable PWA Share Target that receives Instagram URLs and supported image/video files from the Android share sheet and registers them through a loopback-only runtime endpoint.
- Local file-attachment form for selecting images/videos already saved on the device and attaching them to the matching URL record.
- Media file validation by allowlisted MIME type, file signature, per-file and aggregate size limits, and bounded file count.
- SHA-256 asset inventory and explicit `USER_PROVIDED` provenance for media received from the device.
- Local record inspection and loopback-only asset-download endpoints with record-scoped path validation.
- PWA record view exposes archived media as downloadable files for explicit upload to ChatGPT or other tools.

## Explicit boundaries

- No extractor installation, login, cookies, browser profiles, token storage, proxy rotation, stealth mode or access-control bypass.
- No bulk profile or Story downloads in the initial acquisition slice.
- No automated posting, commenting, following, messaging or account mutations.
- No guarantee that unofficial extractors work for every URL or remain compatible with future Instagram changes.
- No claim that a local MCP server automatically gives a remote ChatGPT session access to local files. Remote access requires a separately secured, reachable MCP host and is not deployed here.
- No OCR/ASR pipeline or full-video model transfer yet; MCP can return images and representative video frames.

## Quick start

On Android with Termux, install EKTA dependencies once and start the local runtime:

```bash
python -m pip install -e .
bash tools/start_ici_local.sh
```

Open `http://127.0.0.1:8000/ici/` in Chrome on the same phone and install the PWA. Share an Instagram URL to `EKTA-ICI` to register the link. If the Android share flow supplies a supported image/video file together with the URL, v0.4 stores that file in the record's `assets/` directory. URL-only shares remain supported. The local runtime must remain active. If Instagram shares only a URL, open its ICI record page and use the local media attachment form to select files already saved on the device.

Register a URL from the CLI:

```bash
python tools/instagram_content_intake.py 'https://www.instagram.com/reel/SHORTCODE/'
```

Find the resulting `record.json` path under `.ekta/archive/instagram/`. Install an extractor separately using its official project instructions, then run only after both approvals:

```bash
python tools/instagram_content_acquire.py \
  --record '.ekta/archive/instagram/ICI-REPLACE/record.json' \
  --approve-rights-for-personal-analysis \
  --enable-unofficial-extractor
```

Optional MCP server:

```bash
python -m pip install -e ".[instagram-mcp]"
python -m ekta_runtime.instagram_mcp
```

## Documentation

- [Architecture](ARCHITECTURE.md)
- [Acquisition method assessment](ACQUISITION_METHODS.md)
- [User guide](USER_GUIDE.md)
- [Security, privacy and rights](SECURITY_AND_RIGHTS.md)
- [Portable Agent Skill](skills/instagram-content-ingestion/SKILL.md)
- [Intake record schema](schemas/intake-record.schema.json)
- [Acquisition result schema](schemas/acquisition-result.schema.json)
- [ADR-ICI-0001: acquisition adapters](decisions/ADR-ICI-0001-acquisition-adapters.md)
- [ADR-ICI-0002: Android Share Target](decisions/ADR-ICI-0002-android-share-target.md)
- [ADR-ICI-0003: Android media-file intake](decisions/ADR-ICI-0003-android-media-share-intake.md)

## Verification

Run the focused tests:

```bash
python -m pytest tests/test_instagram_content_intake.py tests/test_instagram_content_acquisition.py tests/test_instagram_share_target.py tests/test_ici_media_share.py -q
```

These tests use fake subprocess runners and local HTTP requests. They do not prove live Instagram extraction, Android device share-sheet behavior, platform-policy compliance, MCP client compatibility, OCR/ASR, or remote ChatGPT connectivity.
