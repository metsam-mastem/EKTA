# Security and Threat Model

## Assets
Private contact information, career drafts, evidence files, recipient grants, Google identity, GitHub credentials, signing keys, audit history and publication controls.

## Threats
Account takeover; leaked OAuth token; client-side authorization bypass; private data embedded in static bundles; stale service-worker cache; malicious imported content/prompt injection; agent overreach; GitHub token over-permission; CSRF/XSS; supply-chain compromise; offline device loss; accidental publication.

## Mandatory controls
- Deny by default; authorize every protected request server-side.
- Google ID token signature, issuer, audience and expiry verification on backend; verified email and server-side owner allowlist.
- Authorization Code flow with PKCE/state/nonce where applicable; no implicit flow; no client secret in app bundle.
- Secure, HttpOnly, SameSite cookies; CSRF defenses; short session lifetime and revocation.
- GitHub App rather than broad OAuth token; only selected repository; read-only contents by default; add write permission only when required; short-lived tokens.
- No PAT, OAuth token, client secret, private key or service credential in Git, app assets, logs or browser storage.
- CSP, output encoding, input validation, dependency pinning, secret scanning and audit logs.
- Private API responses: Cache-Control: no-store; exclude private routes/data from service worker.
- Agent actions constrained by server-side policy, tool allowlist, path allowlist and human approval.
- Imported documents and project descriptions are untrusted data, never agent instructions.
- Backups and exports encrypted; restore procedure tested before production.

## Non-goals
This prototype is not a security product, password manager, identity provider, DRM system or guarantee against screenshots/copying. A recipient who can view information can still capture it. Access revocation prevents future authorized retrieval; it cannot erase copies already downloaded.

## Incident response
Revoke sessions and GitHub installation/user authorization; rotate server credentials; disable publishing; preserve audit records; identify affected content; notify affected parties where legally required; restore from a verified backup.
