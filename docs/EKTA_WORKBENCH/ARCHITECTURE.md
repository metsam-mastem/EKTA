# EKTA Workbench Web v0.1

**Status:** IMPLEMENTED — additive browser interface; repository browsing is read-only  
**Route:** \`/workbench\`  
**Date:** 2026-12-11

## Purpose

EKTA Workbench is a unified web entry point over the existing EKTA Runtime. It provides a professional repository workspace and a direct transition to the existing isometric EKTA World experience. It does not replace the operational workspace, knowledge atlas, specialist workbenches, or canonical repository structure.

## Architecture

- Existing FastAPI application remains the host.
- \`runtime/web/workbench.html\`, \`workbench.css\`, and \`workbench.js\` are an additive frontend slice.
- \`GET /workbench\` serves the new page.
- Existing \`/health\` and \`/api/v1/overview\` supply EKTA runtime status and counts.
- Public GitHub repositories are browsed through the GitHub REST API from the browser.
- Repository connection metadata is stored in browser localStorage; it is not canonical EKTA data and does not sync across browsers.
- \`/workspace\`, \`/world\`, \`/\`, and specialist routes remain unchanged.

## Two experience modes

1. **Studio:** repository list, public repository metadata, recursive file tree, text-file preview, EKTA runtime summary and shortcuts to existing tools.
2. **World:** opens the existing \`/world\` application. The world remains a presentation projection of EKTA's canonical runtime.

## Repository adapter boundary

Version 0.1 implements a public GitHub browser adapter:
- Accepts canonical HTTPS GitHub repository URLs.
- Resolves repository metadata and default branch.
- Retrieves the recursive Git tree.
- Retrieves and displays bounded text files.
- Escapes remote content by rendering it with DOM \`textContent\`.
- Does not execute repository content.

The UI and metadata model are intentionally provider-neutral. Future GitHub-private, GitLab, Codeberg, generic Git remote, and local-folder adapters require separately reviewed authentication, authorization, transport, storage and sandbox contracts.

## Safety and limitations

- Public repositories only; private repository authentication is not implemented.
- Browsing only; no clone, checkout, commit, push, delete, merge, or arbitrary shell execution.
- File preview is limited to 300 KB and to text content returned as Base64 by GitHub.
- The recursive tree is capped by GitHub's API response and the UI displays a truncation notice.
- Browser localStorage is per-browser and must not be treated as a backup or source of truth.
- GitHub unauthenticated API rate limits apply.
- This web interface is not hardened for public multi-user deployment. Existing EKTA runtime security boundaries remain in force.

## Acceptance criteria

- \`/workbench\` is served by the existing FastAPI app.
- The default EKTA repository appears without manual entry.
- A public GitHub URL can be added and selected.
- Repository metadata and file tree load through the public API.
- Text files render as inert text.
- The interface links to existing \`/workspace\` and \`/world\`.
- No canonical EKTA data, stable IDs, taxonomy, or existing routes are modified.
