# Architecture

## Logical layers
1. **Presentation** — public portfolio and owner console; RTL/LTR; keyboard-first; reduced motion.
2. **Identity** — server-verified Google OpenID Connect identity; email allowlist; optional step-up authentication.
3. **Policy** — deny-by-default authorization checked on every server request.
4. **Domain** — profile, career timeline, skills, projects, evidence, audiences, grants and publication versions.
5. **Agent runtime** — propose → validate → diff → request approval → execute; no autonomous secret access.
6. **GitHub adapter** — GitHub App with repository allowlist and minimal fine-grained permissions.
7. **Storage** — canonical Markdown/JSON in EKTA; private runtime data in protected storage; local drafts encrypted in native secure storage where supported.
8. **Sync** — explicit online sync; conflict-aware; immutable audit events.
9. **Delivery** — static web/PWA first; Android package through a native shell after auth and storage are implemented.

## Trust boundaries
- Browser UI is untrusted. Never authorize from a hidden button, localStorage flag, email string, or client-side route.
- Backend verifies Google ID tokens (signature, issuer, audience, expiry, nonce where applicable) and creates a secure session.
- Owner email is configured server-side as an allowlist; email must be verified. No owner email is hard-coded into public source.
- Google sign-in proves identity to the configured relying party; it does not grant GitHub repository access.
- GitHub authorization is a separate consent/install step.
- GitHub App private key, client secrets and access tokens are server-side only.
- Private API responses use no-store; private data is excluded from Service Worker caches and public builds.

## Suggested deployment topology
- Static portfolio: any static host or GitHub Pages for public-only content.
- Auth/API: small serverless functions or a small self-hosted service.
- Session: Secure, HttpOnly, SameSite cookie; CSRF protection for state-changing requests.
- GitHub: GitHub App installed only on EKTA and explicitly selected repositories.
- Local: PWA public read cache; Android wrapper can add OS-backed secure storage and share/export intents.

## Offline contract
Offline is available for public content, locally saved public releases, navigation and non-sensitive drafts. Private data is not synchronized or exposed offline unless a future encrypted local vault is explicitly designed and threat-modelled. Publishing, permission changes, GitHub writes and identity verification require online access.

## Agent execution contract
Agent roles: Curator, Evidence Auditor, Editor, QA, Release Steward.
Allowed autonomously: classify imported notes, draft summaries, validate schemas, run local checks, prepare diffs and open draft PRs within approved paths.
Requires owner approval: publish/reveal claims, send invitations, change access grants, delete data, merge PRs, change workflows, modify secrets, deploy production, or write outside allowlisted paths.
Every action records actor, tool, target, input summary, diff hash, approval, result and timestamp.
