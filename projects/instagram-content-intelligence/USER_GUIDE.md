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
