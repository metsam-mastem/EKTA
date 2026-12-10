# ICI Architecture

## 1. System boundary

ICI is a local-first ingestion and evidence-management subsystem. Its canonical operational records are local JSON manifests and user-controlled media files. EKTA Git stores code, schemas, documentation, tests and curated research—not private Instagram media or authentication secrets.

## 2. Processing pipeline

    User submits Instagram URL
      -> URL validation and normalization
      -> Local intake manifest
      -> Explicit rights and extractor gates
      -> Adapter selection
      -> Bounded media acquisition
      -> File validation, MIME check and SHA-256
      -> Asset manifest update
      -> MCP image / video-frame delivery
      -> Multimodal analysis and source-linked findings
      -> EKTA archive / research / decision workflow

## 3. Runtime components

- `instagram_urls.py`: canonical URL validation shared by CLI, runtime and MCP.
- `instagram_intake.py`: deterministic local record creation.
- `instagram_acquisition.py`: policy-gated `yt-dlp` and `gallery-dl` subprocess adapters, quotas and asset inventory.
- `instagram_mcp.py`: optional stdio MCP interface for local agents.
- `instagram_share.py`: bounded multipart/urlencoded parsing and Instagram-only URL extraction for Android Share Target.
- `/api/v1/ici/records/{id}/assets/{asset_id}`: loopback-only media download with MIME allowlisting, asset-ID validation and resolved-path containment.
- `runtime/web/ici/`: installable PWA manifest, share-target declaration, app shell and service worker.
- `/ici/share`: loopback-only Android Share Target endpoint; `/api/v1/ici/records/{id}` returns the local intake record.
- `tools/instagram_content_intake.py`: URL intake CLI.
- `tools/instagram_content_acquire.py`: media acquisition CLI.
- `skills/instagram-content-ingestion/SKILL.md`: reusable agent operating procedure.

## 4. Adapter contracts and routing

| Content | Default adapter | Scope |
|---|---|---|
| Individual Reel | yt-dlp | Best-effort video retrieval |
| Individual post / carousel | gallery-dl | Best-effort image/media retrieval |
| Profile / Story | None | Unsupported by initial automated acquisition |
| Official professional-account data | Future ESPC adapter | Must reuse the separate Social Platform Connectors contract when integrated |
| User-provided export | Manual/local intake | Preferred when automated access is unavailable |

The two unofficial extractors are optional external executables. ICI does not install them or pass browser cookies, cookies-from-browser, proxy configuration or credentials. Extractor configuration files are ignored. No automatic fallback changes the access method.

## 5. Approval model

Acquisition requires both:
1. `rights_approved=true`: the operator confirms the intended personal-analysis use and local retention are authorized.
2. `allow_unofficial_extractor=true`: the operator explicitly opts into an unofficial, best-effort extraction tool.

These are local operator gates, not a legal determination or platform authorization token. Rights-blocked records are rejected. The MCP client must obtain both approvals from the user before invoking acquisition.

## 6. Asset and provenance model

Each asset records asset ID, relative path, SHA-256, MIME type, byte size and rights status. The record preserves original URL, capture time, selected adapter and acquisition state. Source files are not modified by analysis. The acquisition result has a separate versioned schema.

## 7. Storage

Default local archive:

    .ekta/archive/instagram/ICI-<sha256-prefix>/
      record.json
      acquisition.json
      assets/
      extracted/
      analysis/
      handoff/

Keep the archive outside Git by default. Never commit downloaded media, session state, cookies, access tokens or private content.

## 8. MCP interface

The optional stdio server exposes:
- `register_instagram_url`
- `inspect_instagram_record`
- `acquire_instagram_post`
- `read_instagram_image`
- `extract_instagram_video_frames`
- `prepare_instagram_ai_handoff`

Image and representative video-frame tools return MCP image content to compatible multimodal clients. Video frame extraction requires local `ffmpeg`. Local paths in handoff results are meaningful only to the MCP host and its connected agent.

## 9. Failure states

INVALID_URL, UNSUPPORTED_URL, UNSUPPORTED_CONTENT_TYPE, NOT_AUTHORIZED, LOGIN_REQUIRED, PRIVATE_CONTENT, RATE_LIMITED, RIGHTS_BLOCKED, RIGHTS_APPROVAL_REQUIRED, EXTRACTOR_OPT_IN_REQUIRED, ADAPTER_UNAVAILABLE, EXTRACTION_FAILED, EXTRACTION_TIMEOUT, UNSUPPORTED_MEDIA_FILE, FILE_QUOTA_EXCEEDED and BYTE_QUOTA_EXCEEDED remain distinguishable.

## 10. Android Share Target boundary

The PWA Share Target is designed for installation in Android Chrome from `http://127.0.0.1:8000/ici/` while the EKTA runtime runs on the same device. The API binds only to loopback in the documented deployment command; share intake additionally rejects non-loopback clients and cross-origin requests. It captures the shared URL, not Instagram media. Android/browser version support and end-to-end device behavior require physical-device acceptance testing.

## 11. Explicit non-goals

No access-control bypass, private-account scraping, browser-session harvesting, public multi-tenant MCP endpoint, remote deployment, automated account mutations, OCR/ASR, full-video model streaming or production readiness claim is included in this implementation slice.
