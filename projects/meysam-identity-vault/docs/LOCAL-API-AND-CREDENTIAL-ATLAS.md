# MIV local API and verifiable identity implementation atlas

Reviewed: 2026-12-19

## 1. Existing EKTA foundations reused

The MIV local API is intentionally built on existing EKTA patterns rather than adding a second storage stack:

- `runtime/ekta_runtime/ucm.py`: Python standard-library SQLite storage, private filesystem permissions, symlink rejection, SHA-256 provenance, and SQLite FTS5.
- `runtime/ekta_runtime/security.py`: encrypted AES-256-GCM secret vault and short-lived, payload-bound, one-use approval ledger.
- `docs/UCM/ARCHITECTURE.md` and `docs/UCM/RUNTIME_V0.1.md`: canonical metadata in SQLite, raw assets on disk, FTS5 for local text search, and optional graph/vector adapters.
- `projects/meysam-identity-vault/docs/NETWORKED-EDITION.md`: owner allowlist, OIDC validation, server sessions, CSRF, audit, and explicit owner approval boundaries.

These are architectural references and internal reuse candidates. No claim is made that the production MIV identity backend is complete.

## 2. New local runtime slice

`server/local_api.py` provides:
- loopback-only HTTP listener (refuses non-loopback binds);
- read-only SQLite access for API requests;
- FTS5 search over explicitly PUBLIC portfolio documents;
- strict JSON request shape, bounded request body/query/limit, parameterized FTS query;
- same-host checks, exact local Origin validation for POST, rate limiting, no-store and security headers;
- no write endpoints and no owner-private data exposure.

`initialize_public_index` is a provisioning function. Non-public reclassification deletes a prior public record from both relational and FTS tables. This is a local development/runtime slice, not a production remote API or login system.

## 3. Identity / credential framework reconnaissance

### Credo (OpenWallet Foundation)
- Repository: https://github.com/openwallet-foundation/credo-ts
- Docs: https://credo.js.org/guides/next/getting-started
- Supports issuer, holder and verifier roles, OpenID4VC, DIDComm, W3C VC, SD-JWT VC, mdoc and AnonCreds.
- Its current getting-started guide targets Node.js 22+ or React Native; browsers are not supported. SQLite is offered for a single server instance/local development; PostgreSQL is the default for server-scale storage.
- MIV decision: keep browser/PWA local claims adapter independent; evaluate Credo only as a server-side or React Native credential adapter after the API/auth boundary exists.

### walt.id
- Repository: https://github.com/walt-id/waltid-identity
- Credential schema/examples: https://github.com/walt-id/waltid-identity/tree/main/waltid-applications/waltid-credentials
- Useful as a reference for self-hosted issuer/holder/verifier components and credential catalogues. Do not import its full platform into the MIV core until a concrete interoperability need is accepted.

### W3C sources
- https://github.com/w3c/vc-data-model
- https://github.com/w3c/vc-json-schema
- https://github.com/w3c/vc-data-model-2.0-test-suite
- https://github.com/w3c/vc-test-suite-implementations

A valid proof establishes integrity/authorship under a key and proof suite; issuer trust and truth of the underlying claim remain separate policy questions.

## 4. Google OIDC security contract

Google's server-side ID token guide:
https://developers.google.com/identity/gsi/web/guides/verify-google-id-token

Required server validation includes signature against Google's rotating keys, exact audience, accepted issuer, expiry, and CSRF double-submit validation for the GIS credential POST. Use a maintained Google Auth client library rather than hand-rolling JWT verification. Use the stable `sub` as the account key; email/verified-email and owner allowlist policy are separate authorization checks.

Owner email allowlist values and client secrets remain private deployment configuration. No OIDC client, owner allowlist, production session, or GitHub App credentials are configured by this source tranche.

## 5. Next implementation gates

1. CI must pass on the exact branch head, including Python unittest suite.
2. Browser tests must verify offline shell, IndexedDB and local API same-origin behavior.
3. Add an authenticated server API using a maintained OIDC library, private owner allowlist, secure HttpOnly SameSite sessions, CSRF, server-side authorization and audit.
4. Only then add private claim/evidence endpoints and cross-device sync.
5. Keep Credo optional and isolate it behind an adapter; run pinned interoperability tests before enabling credential verification.

## 6. License and provenance

This atlas links to upstream repositories and official documentation. It does not vendor upstream source code. Review exact repository licenses and transitive dependencies before any future code reuse or package adoption.
