# EKTA Local File Editor

The Local File Editor is a loopback-only, draft-first text editing surface for the existing EKTA repository.

## Route and API

- UI: `/file-editor`
- Open a source file: `POST /api/v1/file-editor/open`
- Stage a proposed revision: `POST /api/v1/file-editor/drafts`
- List staged revisions: `GET /api/v1/file-editor/drafts`
- Inspect a revision and unified diff: `GET /api/v1/file-editor/drafts/{draft_id}`

## Safety contract

- Only loopback clients are accepted; cross-origin and cross-site browser requests are rejected.
- The editor reads UTF-8 text files only, with a 512 KiB per-file and per-draft limit.
- Absolute paths, traversal, symlinks, protected directories, environment files, credentials, key material, databases, and unsupported extensions are rejected.
- A draft must carry the SHA-256 hash of the source version that was opened. If the source changes before staging, the request fails with HTTP 409.
- Every save creates a new immutable JSON draft under `.ekta/workspace/file-drafts/`; the source file is never overwritten.
- Draft inspection compares the proposed content with the current source and reports whether the source is unchanged.
- No Git operations, network calls, shell execution, model calls, canonical writes, or hardware I/O are performed.

## Workflow

1. Open a repository-relative text file.
2. Edit the in-memory copy in the browser.
3. Save a draft; this creates a separate review artifact.
4. Inspect the unified diff and source freshness flag.
5. Apply any accepted change manually through the normal repository review process.

This is intentionally a first safe editing slice, not a full IDE or an automatic patch applier. The interface does not silently apply, commit, or execute proposed changes.
