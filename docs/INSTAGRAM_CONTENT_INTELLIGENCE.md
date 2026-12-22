# Instagram Content Intelligence — EKTA-ICI

ICI is EKTA's local-first Instagram URL intake, media acquisition and AI handoff subsystem.

- Project overview and status: [ICI README](../projects/instagram-content-intelligence/README.md)
- Architecture: [ICI Architecture](../projects/instagram-content-intelligence/ARCHITECTURE.md)
- User guide: [ICI User Guide](../projects/instagram-content-intelligence/USER_GUIDE.md)
- Security and rights: [Security and Rights](../projects/instagram-content-intelligence/SECURITY_AND_RIGHTS.md)
- Acquisition method assessment: [Acquisition Methods](../projects/instagram-content-intelligence/ACQUISITION_METHODS.md)
- Portable Agent Skill: [Instagram Content Ingestion](../projects/instagram-content-intelligence/skills/instagram-content-ingestion/SKILL.md)

## Status

ICI v0.2 adds URL intake, opt-in local media acquisition, provenance and hashing, a local stdio MCP interface, image delivery and bounded video-frame extraction. The implementation is proposed on PR #77. Live Instagram access, live MCP interoperability, OCR/ASR, remote ChatGPT connectivity and production deployment are NOT RUN.

## Integration boundary

The separate Social Platform Connectors workstream (PR #76) contains an official Instagram Graph API client for eligible professional accounts. ICI does not duplicate that client. An official API adapter can be added after the connector contract is reviewed and merged.


## Android Share Target — v0.3

ICI v0.3 adds an installable PWA Share Target for Android Chrome. It accepts bounded multipart or URL-encoded share payloads, validates Instagram URLs, and stores local intake records. It does not automatically download media. The local EKTA runtime must run on the same device and bind to 127.0.0.1; share intake and record/asset inspection reject non-loopback clients and cross-origin requests. Physical Android share-sheet acceptance and live provider acquisition remain NOT RUN.

Start with `bash tools/start_ici_local.sh`, open `http://127.0.0.1:8000/ici/` on the same phone, install the PWA, then share an Instagram post or Reel to EKTA-ICI.
