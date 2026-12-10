# Instagram Content Intelligence — EKTA-ICI

ICI is EKTA's local-first Instagram URL intake, media acquisition and AI handoff subsystem.

- Project overview and status: [ICI README](../projects/instagram-content-intelligence/README.md)
- Architecture: [ICI Architecture](../projects/instagram-content-intelligence/ARCHITECTURE.md)
- User guide: [ICI User Guide](../projects/instagram-content-intelligence/USER_GUIDE.md)
- Security and rights: [Security and Rights](../projects/instagram-content-intelligence/SECURITY_AND_RIGHTS.md)
- Acquisition method assessment: [Acquisition Methods](../projects/instagram-content-intelligence/ACQUISITION_METHODS.md)
- Portable Agent Skill: [Instagram Content Ingestion](../projects/instagram-content-intelligence/skills/instagram-content-ingestion/SKILL.md)

## Status

ICI v0.3 adds URL intake, opt-in local media acquisition, provenance and hashing, a local stdio MCP interface, image delivery, bounded video-frame extraction and an Android-installable PWA Share Target. Physical Android share-sheet behavior, live Instagram access, live MCP interoperability, OCR/ASR, remote ChatGPT connectivity and production deployment remain NOT RUN.

## Integration boundary

The separate Social Platform Connectors workstream (PR #76) contains an official Instagram Graph API client for eligible professional accounts. ICI does not duplicate that client. An official API adapter can be added after the connector contract is reviewed and merged.
