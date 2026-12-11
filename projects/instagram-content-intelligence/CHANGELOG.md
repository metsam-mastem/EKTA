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
- Added PWA icons, manifest install metadata, app shell and service worker.
- Added loopback-only media download links with asset identity, MIME, size, hash and path-containment checks.
- Added API and parser tests; physical Android share-sheet validation remains NOT RUN.
- Documented the boundary between local MCP and remote ChatGPT connectivity.

## 0.4.0 — 2026-12-11

- Added bounded multipart Android media-file Share Target intake while preserving URL-only compatibility.
- Added allowlisted MIME and file-signature checks, 25 MiB request cap, 20 MiB per-file cap and eight-file maximum.
- Added server-generated asset IDs, SHA-256 metadata, byte-size checks and `USER_PROVIDED` provenance.
- Added local asset download regression tests and updated PWA share-target manifest.
- Physical Android acceptance and live Instagram provider validation remain NOT RUN.

