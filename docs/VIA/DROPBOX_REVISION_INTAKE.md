# VIA — Dropbox Revision-Safe Intake v1

**Document ID:** EKTA-VIA-DROPBOX-INTAKE-0001  
**Status:** IMPLEMENTATION CANDIDATE  
**Scope:** read-only revision listing and bounded local staging; no live account scan or OAuth flow.

## Verified Dropbox API contract

### Revision identity

Dropbox file metadata exposes:
- file ID: stable across moves and renames;
- rev: immutable reference to a specific file version;
- size and content_hash: expected byte count and integrity reference.

The File Access guide explicitly distinguishes path, file ID and revision references. A revision can be addressed as a path of the form rev:<revision-id> for version-pinned access.

### List revisions

POST https://api.dropboxapi.com/2/files/list_revisions

Required OAuth scope: files.metadata.read.

Request fields include path, limit (1–100), mode and optional before_rev. The response includes entries, has_more and is_deleted. When has_more is true in path mode, pass the last returned revision ID as before_rev to fetch the next page. The API documents that before_rev pagination is path-mode only. ID mode is useful for tracking a file across moves and renames, but cannot use before_rev pagination. The adapter refuses to silently truncate ID-mode history when has_more is true.

### Download a pinned revision

POST https://content.dropboxapi.com/2/files/download

Required OAuth scope: files.content.read.

The request arguments are JSON in Dropbox-API-Arg. The response body contains bytes; Dropbox-API-Result carries the metadata. The adapter requests path=rev:<revision-id>, then verifies returned file ID, revision, size and content_hash before writing a VERIFIED manifest.

### Dropbox content_hash

The hash is not a plain SHA-256 of the entire file. Dropbox specifies:
1. Split into 4 MiB (4,194,304-byte) blocks.
2. SHA-256 each block.
3. Concatenate the 32-byte binary block digests.
4. SHA-256 the concatenated digest bytes and hex-encode.
5. Empty file: hash SHA-256 of the empty byte string.

The implementation streams blocks and does not load the complete file into memory. It also records an ordinary local SHA-256 for independent local integrity checks.

### Range requests

Dropbox content-download endpoints support a single HTTP byte range. A valid partial response is 206 with Content-Range; 416 indicates an unsatisfiable range. If Dropbox ignores Range it can return 200 with the full file. Never append a response to a partial file unless status and Content-Range match the requested offset and total length.

V1 intentionally restarts a revision from byte zero after an interrupted stream. Resume support is deferred until a separate test contract exists; immutable rev pinning plus content_hash verification is preferred over unsafe partial append. No partial response is ever appended to a prior attempt.

### Errors and throttling

- 400: malformed request; do not retry unchanged.
- 401: token invalid/expired or missing scope; re-authenticate, do not blindly retry.
- 403: permission or account restriction; user action may be required.
- 409: endpoint-specific conflict; inspect the typed error.
- 429: respect Retry-After when supplied; otherwise use bounded exponential backoff.
- 500+: bounded exponential backoff.

The client retries only 429/5xx and transient transport failures, with a maximum attempt count and maximum Retry-After delay. It never logs the access token.

## Local staging contract

- Access token is injected at runtime; it is not stored in the repository or manifest.
- Only a revision object with valid file ID, immutable rev, size and 64-hex content_hash is accepted.
- Files above max_bytes are rejected before download.
- Data is streamed to a private payload.part inside a new revision-keyed staging directory.
- Response metadata, exact byte count and Dropbox content_hash must all match.
- Only then is payload.bin atomically promoted and manifest.json written as the final VERIFIED commit marker.
- Any exception removes the exact staging directory created by that attempt. Existing revision directories are never overwritten.
- The intake is read-only against Dropbox. It does not delete, move, rename, share or modify source files.

## Non-downloadable files

Some cloud-native files (including Google Docs/Sheets/Slides, Dropbox Paper and certain Microsoft Office documents) are not directly downloadable. Dropbox documents an export endpoint for supported types. V1 rejects non-downloadable revisions rather than silently exporting a different representation.

## Commands / integration boundary

This module is a transport and staging library, not an OAuth app or account scanner. The caller must supply a valid token with the two required scopes. The existing Dropbox metadata PR remains draft until the account owner explicitly authorizes connection and scope.

## Tests

Fake local HTTP server tests cover:
- revision pagination and the ID-mode pagination restriction;
- revision-pinned download and response metadata matching;
- Dropbox content_hash algorithm and local SHA-256;
- HTTP 429 Retry-After handling;
- size limit, existing destination and no-overwrite behavior;
- changed revision metadata, content hash mismatch, interrupted stream and timeout;
- cleanup of failed staging directories.

No live Dropbox credentials, account access or external network call is used by tests.


## Authoritative references

All references below are Dropbox's current developer documentation, checked 2026-12-16:

1. [Files/List Revisions API](https://docs.dropboxapi.com/dropbox-api/api-reference/user-endpoints/files/list-revisions) — request mode, before_rev pagination, has_more, is_deleted and files.metadata.read scope.
2. [Files/Download API](https://docs.dropboxapi.com/dropbox-api/api-reference/user-endpoints/files/download) — POST endpoint, Dropbox-API-Arg, Dropbox-API-Result, request ID and files.content.read scope.
3. [File Access guide](https://docs.dropboxapi.com/dropbox-api/docs/file-access) — file ID stability, revision references, folder pagination and non-downloadable files.
4. [Content Hash guide](https://docs.dropboxapi.com/dropbox-api/docs/technical-reference/content-hash) — exact 4 MiB block hashing algorithm.
5. [Error Handling guide](https://docs.dropboxapi.com/dropbox-api/docs/error-handling) — 400/401/403/409/429/500 behavior, Retry-After and backoff guidance.

The adapter intentionally implements only the documented read-only operations required for revision listing and pinned download. OAuth consent, account scanning, exports and resumable range transfers are separate future capabilities.
