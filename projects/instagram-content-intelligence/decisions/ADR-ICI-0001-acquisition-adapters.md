# ADR-ICI-0001: Local-first optional acquisition adapters

- Status: PROPOSED FOR REVIEW
- Date: 2026-12-10
- Scope: EKTA-ICI media acquisition and agent access

## Context

ICI v0.1 registers Instagram URLs and creates local manifests but does not acquire media. The user requires a reusable path for compatible AI agents to inspect and analyze media while preserving EKTA's local-first and non-destructive architecture.

## Decision

1. Keep ICI as a project subsystem under `projects/instagram-content-intelligence/`.
2. Reuse EKTA's Python runtime package and existing URL intake model; do not create a separate repository or duplicate taxonomy.
3. Implement optional best-effort extractors: yt-dlp for individual Reels and gallery-dl for individual posts/carousels.
4. Require separate operator approval for personal-analysis retention and explicit opt-in to unofficial extractors.
5. Keep extractor tools externally installed and replaceable; ICI does not install or update them.
6. Do not pass credentials, cookies, browser profiles or proxy settings; ignore extractor configuration files.
7. Preserve media locally with provenance, MIME, byte size and SHA-256; keep the archive outside Git.
8. Expose a local stdio MCP interface for compatible agents. Image content and bounded video frames are returned through MCP.
9. Keep the existing Social Platform Connectors (ESPC) workstream separate until its PR is reviewed and merged; future official Graph API reuse must happen through an explicit adapter boundary, not duplicated connector code.

## Alternatives considered

- Official Meta Graph API only: strongest platform authority, but requires an eligible professional account and approved permissions and cannot serve every public URL.
- Hosted extraction provider: faster to operate, but introduces cost, third-party data transfer, provider-specific terms and credential exposure.
- Local optional extractors plus manual fallback: selected for low initial cost, local control and replaceable adapters; trades off best-effort reliability and requires rights/policy review.

## Consequences

- Public URLs may still fail or return incomplete media; no bypass is attempted.
- Local MCP clients can inspect media, but remote ChatGPT access requires a separately secured reachable host or explicit file handoff.
- Extractor compatibility and current platform terms must be rechecked periodically.
- Live provider, MCP interoperability and production validation remain NOT RUN until evidence is collected.
