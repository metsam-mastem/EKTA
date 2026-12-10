# ICI Changelog

## 0.2.0 — 2026-12-10

- Moved URL normalization and intake-record creation into reusable EKTA runtime modules.
- Added optional yt-dlp and gallery-dl subprocess adapters for individual Reels and posts.
- Added separate rights approval and unofficial-extractor opt-in gates.
- Added extractor configuration isolation, no-cookie/no-proxy invocation, timeout and media quotas.
- Added MIME allowlisting, symlink/path checks, SHA-256 asset inventory and acquisition result schema.
- Added acquisition CLI and optional stdio MCP server.
- Added MCP image delivery and bounded ffmpeg video-frame extraction for multimodal clients.
- Added reusable Instagram Content Ingestion Agent Skill and operating documentation.
- Live Instagram acquisition, remote ChatGPT MCP connectivity and production deployment remain NOT RUN.

## 0.3.0 — 2026-12-10

- Added Android Web Share Target PWA for Instagram URLs.
- Added bounded multipart and URL-encoded share payload parsing.
- Added loopback-only share intake and record-inspection API routes.
- Added 192px and 512px PWA raster icons and manifest install metadata.
- Added loopback-only media download links for explicit handoff to ChatGPT mobile, with asset identity, MIME and path-containment checks.
- Added same-origin / Fetch Metadata checks and Android PWA app shell.
- Added API and parser tests; physical Android share-sheet validation remains NOT RUN.
- Documented the boundary between local MCP and remote ChatGPT connectivity.

## 0.4.0 — 2026-12-10

- Extended the Android PWA Share Target to accept supported image/video files alongside Instagram URLs.
- Preserved URL-only sharing through the same endpoint for compatibility with existing share flows.
- Added MIME allowlisting, file-signature validation, 25 MiB request cap, 20 MiB per-file cap and eight-file maximum.
- Added record-scoped media persistence, SHA-256 metadata and `USER_PROVIDED` provenance.
- Added parser, validation, record-persistence and loopback API tests; physical Android device acceptance remains NOT RUN.
