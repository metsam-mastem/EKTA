# ICI User Guide

## 1. Register an Instagram URL

From the EKTA repository root:

```bash
python tools/instagram_content_intake.py 'https://www.instagram.com/reel/SHORTCODE/'
```

The command validates the host and HTTPS scheme, normalizes the URL, derives a deterministic record ID and writes a local `record.json`. Repeating the same normalized URL returns the existing record. The command does not contact Instagram.

Default record path:

```text
.ekta/archive/instagram/ICI-<record-id>/record.json
```

## 2. Install optional extractor tools

Install `yt-dlp` and/or `gallery-dl` separately using the upstream installation instructions. ICI does not install software or update external tools. Reel URLs default to yt-dlp; individual post/carousel URLs default to gallery-dl.

## 3. Acquire media after explicit approval

```bash
python tools/instagram_content_acquire.py \
  --record '.ekta/archive/instagram/ICI-REPLACE/record.json' \
  --approve-rights-for-personal-analysis \
  --enable-unofficial-extractor
```

Optional adapter selection:

```bash
python tools/instagram_content_acquire.py --record PATH --adapter yt-dlp \
  --approve-rights-for-personal-analysis --enable-unofficial-extractor
```

The two flags are separate gates. Use them only when the intended personal analysis and local retention are authorized and you explicitly accept the risks of unofficial extractors. The command does not accept passwords, cookies or browser profiles.

## 4. Local MCP server for compatible agents

Install the optional SDK and start the stdio server:

```bash
python -m pip install -e ".[instagram-mcp]"
python -m ekta_runtime.instagram_mcp
```

Configure your local MCP-compatible agent to launch that command from the EKTA repository root. The server provides:

- `register_instagram_url`
- `inspect_instagram_record`
- `acquire_instagram_post`
- `read_instagram_image`
- `extract_instagram_video_frames`
- `prepare_instagram_ai_handoff`

For image posts and carousel slides, `read_instagram_image` returns image content. For Reels, `extract_instagram_video_frames` returns up to eight representative frames; it requires ffmpeg. This is not a complete video stream or speech transcript.

A local MCP server can provide media to a compatible local agent. It does not automatically expose your phone or computer files to a remote ChatGPT session. Remote ChatGPT connectivity would require a separately secured, reachable MCP service or a supported file handoff; no such service is deployed by this PR.

## 5. Analyze and reuse

Use `prepare_instagram_ai_handoff` to retrieve source URL, record status, asset IDs, file hashes, local paths and an analysis instruction. Ask the agent to separate visible/audio evidence from interpretation, preserve asset IDs and identify uncertain claims.

Keep `record.json`, `acquisition.json`, original assets and analysis outputs together. The archive is local and is not committed to Git.

## 6. Supported scope and failures

- Automated acquisition supports individual posts and Reels only.
- Profile and Story URLs can be registered but are not automated download targets in this version.
- LOGIN_REQUIRED, PRIVATE_CONTENT and RATE_LIMITED must stop the automated path; do not attempt access-control bypass.
- ADAPTER_UNAVAILABLE means install the optional executable separately or use a user-provided export.
- EXTRACTION_FAILED means no successful media acquisition is claimed.
- Unsupported media, path escapes, symlinks and quota violations are rejected.

## 7. Tests

```bash
python -m pytest tests/test_instagram_content_intake.py tests/test_instagram_content_acquisition.py -q
```

Tests use fake subprocess runners and do not contact Instagram. Live provider tests, MCP client interoperability, OCR/ASR and remote ChatGPT connectivity remain NOT RUN.

## Android Share Sheet integration (v0.3)

1. In Termux, install EKTA runtime dependencies once: `python -m pip install -e .`.
2. From the EKTA repository root, start the local server: `bash tools/start_ici_local.sh`.
3. On the same phone, open `http://127.0.0.1:8000/ici/` in Chrome.
4. Install EKTA-ICI using Chrome menu → Install app (or Add to Home screen where offered).
5. In Instagram, open a post or Reel → Share → choose EKTA-ICI.
6. The share target validates the URL and stores a record under `.ekta/archive/instagram/`.

The server is loopback-only for share intake. It rejects non-loopback clients and cross-origin requests. Keep the Termux runtime active while sharing. This step captures the URL only; media acquisition remains a separate operation requiring explicit approval. If EKTA-ICI is missing from Android's share sheet, open the PWA once after installation and verify the browser supports Web Share Target. Physical Android acceptance is NOT RUN.

## v0.4 — Sharing media files with a URL

The installed PWA accepts URL-only shares and, where the Android source supplies files, URL-plus-media shares. Supported formats: JPEG, PNG, WebP, GIF, AVIF, MP4, WebM and QuickTime. Maximum request size: 25 MiB; maximum per file: 20 MiB; maximum files: eight. Files are signature-checked and stored under the matching ICI record with SHA-256 and `USER_PROVIDED` provenance. The system does not fetch Instagram media automatically. A file shared by the user is not automatically licensed for redistribution.

Run the focused tests:

```bash
python -m pytest tests/test_instagram_content_intake.py tests/test_instagram_content_acquisition.py tests/test_instagram_share_target.py tests/test_ici_media_share.py -q
```

Physical Android acceptance and real provider tests remain NOT RUN.

