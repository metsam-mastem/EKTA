---
name: instagram-content-ingestion
description: Register Instagram post and Reel URLs, acquire authorized media into the EKTA local archive, and prepare source-linked multimodal analysis handoffs through the ICI MCP server or CLI.
---

# Instagram Content Ingestion

Use this skill when a user supplies an Instagram post/Reel URL, asks to inspect its media, or wants a source preserved for later AI analysis.

## Runtime prerequisites

- EKTA repository checkout with Python 3.11+.
- Optional extractors installed separately: `yt-dlp` for Reels and `gallery-dl` for posts/carousels.
- Optional MCP SDK: `python -m pip install -e ".[instagram-mcp]"`.
- MCP server: `python -m ekta_runtime.instagram_mcp` (stdio transport).
- Default archive: `.ekta/archive/instagram/`; keep it outside Git.

## MCP workflow

1. Call `register_instagram_url(url)`.
2. Inspect the returned record ID with `inspect_instagram_record(record_id)`.
3. Do not acquire media until the user has explicitly authorized local personal-analysis retention and separately opted into unofficial extractor use.
4. Call `acquire_instagram_post(record_id, rights_approved=true, allow_unofficial_extractor=true)` only after both approvals.
5. Call `read_instagram_image(record_id, asset_id)` for image/carousel assets.
6. Call `extract_instagram_video_frames(record_id, asset_id)` for bounded visual inspection of a video.
7. Call `prepare_instagram_ai_handoff(record_id)` to return the source URL, asset identities, local paths and analysis instructions.

MCP image tools return image content to compatible multimodal clients. Video tools return representative frames, not the complete video stream or a guaranteed transcript.

## CLI workflow

Register a URL:

```bash
python tools/instagram_content_intake.py 'https://www.instagram.com/reel/SHORTCODE/'
```

Acquire only after explicit approval:

```bash
python tools/instagram_content_acquire.py \
  --record '.ekta/archive/instagram/ICI-REPLACE/record.json' \
  --approve-rights-for-personal-analysis \
  --enable-unofficial-extractor
```

Use `--adapter yt-dlp` or `--adapter gallery-dl` only when automatic selection is unsuitable.

## Hard constraints

- Never ask for, store, or transmit Instagram passwords, browser profiles, session cookies or raw tokens.
- Never add cookie files, browser-cookie options, proxy rotation, stealth settings or login bypass.
- Never bypass private-account restrictions, authentication, rate limits, age gates or platform controls.
- Only individual post and Reel URLs are supported by the initial extractor workflow; profiles and Stories are not bulk-download targets.
- Treat extractor support as best-effort and subject to upstream changes and platform terms.
- Do not redistribute, publish, index publicly or commercially reuse downloaded media without a separate rights review.
- Keep source URL, capture time, adapter, file hash, MIME type and byte size with each asset.
- A successful URL registration is not a successful media acquisition. Only report media as available after file inventory and hash verification.
- If the extractor is unavailable or access is blocked, stop and request a user-provided export/upload. Do not silently change access methods.

## Status reporting

Use the repository's evidence vocabulary: PASS, FAIL, NOT_RUN, BLOCKED. Distinguish a local unit-test pass from a live Instagram acquisition test. Do not claim a URL is viewable by a remote ChatGPT session merely because the local MCP server can access its files.
