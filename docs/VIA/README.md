# VIA — Verified Intake Adapter

VIA is a read-only source-media acquisition layer for EKTA. It preserves original bytes, records provenance and separates pending/failed downloads from verified artifacts.

## Dropbox revision-safe intake

See [Dropbox Revision-Safe Intake](DROPBOX_REVISION_INTAKE.md) for the API contract, revision identity rules, content hash algorithm, security boundaries and tests.

The standard-library client lives at tools/via/dropbox_revision.py. It requires an access token injected at runtime; it does not implement OAuth or scan an account. Tests use a fake local HTTP server only.

The adapter stages only immutable revisions and commits a VERIFIED manifest after metadata, byte count and Dropbox content_hash all match.
