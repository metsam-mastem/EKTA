# EKTA Artifact Workbench — Architecture

**Document ID:** EKTA-ARCH-AWB-0001  
**Version:** 0.1.0  
**Status:** IMPLEMENTED FOUNDATION / VALIDATION PENDING

## 1. Context and boundaries

AWB is a browser-local artifact intake and editing surface within EKTA Studio. The browser is the presentation and local persistence layer; EKTA Runtime remains the host. The canonical repository is Git. IndexedDB is a rebuildable working copy, not the canonical source of truth.

## 2. Component model

| Component | Responsibility | 0.1 state |
|---|---|---|
| Intake UI | Select individual files or a directory | Implemented |
| Text classifier | Extension allow-list and size limits | Implemented |
| Project state | Active project and active file | Implemented |
| Local persistence | IndexedDB project records | Implemented |
| Source editor | Plain-text source editing | Implemented |
| Preview | Self-contained HTML in isolated iframe | Implemented |
| Package export | JSON package containing project metadata and files | Implemented |
| PWA shell | Static asset cache for offline shell | Implemented |
| Model connector | OpenAI-compatible chat-completions request | Implemented |
| ZIP adapter | Archive preflight and safe extraction | Not implemented |
| Git adapter | Local/remote version control | Not implemented |
| Native Claude/Gemini adapters | Vendor-specific OAuth/session and import | Not implemented |
| Build runtime | Isolated project builds | Not implemented |

## 3. Data contract

A portable project package has this shape:

```json
{
  "format": "ekta-artifact-project",
  "version": "0.1.0",
  "project": {
    "id": "project-<timestamp>",
    "name": "Project name",
    "activePath": "index.html"
  },
  "files": {
    "index.html": "<!doctype html>..."
  }
}
```

All file paths are normalized to relative paths. Path traversal segments and empty path components are removed. Each text file is bounded to 5 MiB and each import batch to 25 MiB.

## 4. Preview isolation

The preview runs in an iframe with only the `allow-scripts` sandbox token. It does not receive same-origin privileges, forms, popups, downloads, top navigation or direct DOM access to the parent. The injected CSP blocks network connections and external resource classes. Preview is currently intended for self-contained HTML. Local linked assets are not resolved in 0.1.

## 5. Model connector contract

Request:
- HTTP method: POST
- Path: `{endpoint}/chat/completions`
- Content-Type: `application/json`
- Optional Authorization: Bearer token
- Body: OpenAI-compatible `model` and `messages` fields

Expected response:
- `choices[0].message.content`

Endpoint and model name are stored in localStorage. API key is held only in JavaScript memory and is not written to persistent browser storage. This is not a backend proxy; CORS must be configured by the gateway. Never point the connector at an untrusted endpoint.

## 6. Offline behavior

The service worker caches the application shell. Imported source projects remain in IndexedDB. Model requests require a reachable gateway and therefore are unavailable when disconnected unless the gateway itself is local and running. Offline PWA installation requires an HTTP(S) origin and a successful initial load.

## 7. Extension points

- Import adapters: file and archive readers with explicit limits and provenance.
- Preview adapters: framework-aware bundlers and isolated browser workers.
- Model adapters: OpenAI-compatible gateway first; native provider adapters only behind a secure backend or trusted local proxy.
- Storage adapters: IndexedDB, File System Access API and Git worktree integration.
- Delivery adapters: UAPGE for build and packaging operations.

## 8. Required next validation

1. Static frontend validation and JavaScript syntax check.
2. Unit tests for path normalization, file allow-list and package format.
3. Browser tests for iframe isolation and CSP behavior.
4. Offline service-worker reload test.
5. Model gateway contract test against a controlled mock endpoint.
6. Import size-limit and malformed-file tests.
