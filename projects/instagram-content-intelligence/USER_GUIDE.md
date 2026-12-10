# ICI User Guide (v0.4)

## 1. Android Share Sheet integration

The ICI Share Target is a Progressive Web App (PWA) intended for Android Chrome. It registers shared Instagram URLs and, when the Android share payload includes supported media files, stores those files in the local EKTA archive. URL-only shares remain supported.

1. In Termux, install EKTA runtime dependencies once: `python -m pip install -e .`.
2. From the EKTA repository root, start the local server: `bash tools/start_ici_local.sh`.
3. On the same phone, open `http://127.0.0.1:8000/ici/` in Chrome.
4. Install EKTA-ICI using Chrome menu → Install app (or Add to Home screen where offered).
5. In Instagram, open a post or Reel → Share → choose EKTA-ICI.
6. The share target validates the URL and stores a record under `.ekta/archive/`. If the share payload includes image/video files, supported files are attached under that record's `assets/` directory and indexed with SHA-256.

The server is loopback-only for share intake. It rejects non-loopback clients and cross-origin requests. v0.4 accepts JPEG, PNG, WebP, GIF, AVIF, MP4, WebM and QuickTime files. Request body maximum is 25 MiB, each file maximum is 20 MiB, and up to eight files are accepted. Files are signature-checked; unsupported or mismatched content is rejected. Keep the Termux runtime active while sharing. If EKTA-ICI is missing from Android's share sheet, open the PWA once after installation and verify the browser supports Web Share Target. Android Chrome supports this feature; Firefox for Android and Safari do not.

### 1.1 Attach files manually

If Instagram shares only the URL, open the ICI record page. The source URL is prefilled in the local media attachment form. Select one or more files already saved on the device and submit the form. To attach files to a different or new record, paste that Instagram URL into the same field. Files are stored under that URL's record after the same MIME, signature, size and loopback checks used by Android media sharing.

## 2. Register an Instagram URL

From the EKTA repository root:

```bash
python tools/instagram_content_intake.py 'https://www.instagram.com/reel/SHORTCODE/'
```

The command validates the host and HTTPS scheme, normalizes the URL, derives a deterministic record ID and writes a local `record.json`. Repeating the same normalized URL returns the existing record. The command does not contact Instagram.

Default record path:

```text
.ekta/archive/instagram/ICI-<record-id>/record.json
```

## 3. Install optional extractor tools

Install `yt-dlp` and/or `gallery-dl` separately using the upstream installation instructions. ICI does not install software or update external tools. Reel URLs default to yt-dlp; individual post/carousel URLs default to gallery-dl.

## 4. Acquire media after explicit approval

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

## 5. Local MCP server for compatible agents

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

A local MCP server can provide media to a compatible local agent. It does not automatically expose your phone or computer files to a remote ChatGPT session. Custom MCP connections in ChatGPT are currently a web/workspace feature with plan and admin restrictions; the Free mobile app cannot simply attach to this local stdio server. Remote connectivity requires a separately secured reachable MCP endpoint or Secure MCP Tunnel in a supported product surface. No remote endpoint or tunnel is deployed here. For immediate ChatGPT mobile analysis, share the URL to ChatGPT and attach the downloaded image/video or exported screenshots if the URL itself is not accessible.

## 6. Analyze and reuse

Use `prepare_instagram_ai_handoff` to retrieve source URL, record status, asset IDs, file hashes, local paths and an analysis instruction. Ask the agent to separate visible/audio evidence from interpretation, preserve asset IDs and identify uncertain claims.

For ChatGPT mobile, open the local ICI record page after acquisition and use the media links under the record to download the image/video files. Then attach the downloaded files to the ChatGPT conversation. This is an explicit file handoff; the ChatGPT app does not directly read the Termux archive. For a Reel, use representative frames or screenshots if the chat surface does not accept or analyze the video file.

Keep `record.json`, `acquisition.json`, original assets and analysis outputs together. The archive is local and is not committed to Git.

## 7. Supported scope and failures

- Automated acquisition supports individual posts and Reels only.
- Profile and Story URLs can be registered but are not automated download targets in this version.
- LOGIN_REQUIRED, PRIVATE_CONTENT and RATE_LIMITED must stop the automated path; do not attempt access-control bypass.
- ADAPTER_UNAVAILABLE means install the optional executable separately or use a user-provided export.
- EXTRACTION_FAILED means no successful media acquisition is claimed.
- Unsupported media, path escapes, symlinks and quota violations are rejected.

## 8. Tests

```bash
python -m pytest tests/test_instagram_content_intake.py tests/test_instagram_content_acquisition.py tests/test_instagram_share_target.py tests/test_ici_media_share.py -q
```

Tests use fake subprocess runners and do not contact Instagram. Live provider tests, MCP client interoperability, OCR/ASR and remote ChatGPT connectivity remain NOT RUN.
