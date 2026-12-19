# Architecture Decision Records

## ADR-001 — Separate public profile from owner console
Status: ACCEPTED. The public portfolio is a static projection of approved data; private editing is a separate authenticated application. This prevents hidden private data from shipping to the browser.

## ADR-002 — Google OIDC for identity, not authorization
Status: ACCEPTED. Google proves identity to the relying party. Server-side allowlist and resource policy decide owner access. GitHub access requires separate GitHub App installation/authorization.

## ADR-003 — GitHub App over personal access token
Status: ACCEPTED. Use fine-grained repository permissions and short-lived credentials. Begin with read-only contents on EKTA; add write only for approved branch/PR operations.

## ADR-004 — Offline public-first
Status: ACCEPTED. Cache public release assets only. Online is required for authentication, access grants, publishing, GitHub operations and agent actions that change remote state.

## ADR-005 — Agent proposes, owner approves
Status: ACCEPTED. Agent may prepare a diff and validation report; publishing, permission changes, merge, delete and deployment require owner confirmation.

## ADR-006 — Lightweight modular web core
Status: ACCEPTED. Plain HTML/CSS/JS for the public shell and admin prototype; introduce backend/native dependencies only where required by verified security or platform capability.
