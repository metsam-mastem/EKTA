# JARYAN Termux Bridge — Architecture

## 1. Objective

Provide a small, no-root, Android-first filesystem bridge that exposes narrowly scoped Termux file operations through MCP Streamable HTTP and a responsive browser panel.

## 2. Component topology

```mermaid
flowchart TD
  AI[ChatGPT / MCP Client]
  CF[HTTPS Cloudflare Tunnel]
  TERMUX[Termux Runtime]
  AUTH[Bearer Token Gate]
  MCP[MCP Streamable HTTP]
  UI[Responsive Web Panel]
  FS[Scoped Filesystem Adapter]
  HOME[Termux HOME]
  SHARE[Android Shared Storage]
  AI --> CF --> TERMUX --> AUTH
  AUTH --> MCP --> FS
  AUTH --> UI --> FS
  FS --> HOME
  FS --> SHARE
```

## 3. Responsibilities

| Component | Responsibility |
|---|---|
| EKTA repository | Canonical source, install/update scripts, docs, CI |
| Termux installer | Install Python dependencies, initialize storage, create local secret |
| Bridge runtime | Authenticate requests, expose MCP tools and dashboard API |
| Filesystem adapter | Resolve paths, enforce root allowlist, perform bounded operations |
| Cloudflare Tunnel | Outbound encrypted transport from phone to HTTPS endpoint |
| MCP client | Discover and invoke approved file tools |
| Web panel | Interactive browsing and editing in a browser |

## 4. Runtime contract

- Bind the local server only to `127.0.0.1:8765`.
- MCP endpoint: `/mcp`.
- Dashboard endpoint: `/`.
- API endpoints: `/api/status`, `/api/list`, `/api/read`, `/api/write`, `/api/mkdir`, `/api/delete`, `/api/search`, `/api/upload`, `/api/download`.
- Require bearer authentication for all API and MCP requests.
- Permit only Termux home and the configured shared-storage root.
- Never expose arbitrary shell execution.
- Deletion requires explicit confirmation.
- Bound response size, file size, search depth/result count and upload size.

## 5. Activation sequence

`INSTALL → GENERATE_LOCAL_TOKEN → START_LOCAL_SERVICE → START_OUTBOUND_TUNNEL → COPY_HTTPS_MCP_URL → CONFIGURE_MCP_CLIENT → DISCOVER_TOOLS → VERIFY_READ_ONLY → ENABLE_WRITES`

The user runs the device commands. The assistant cannot independently start a Termux process or establish a tunnel from GitHub.

## 6. UI contract

The responsive panel provides:
- path navigation and directory listing;
- filename search;
- text-file preview and edit;
- folder creation;
- file upload and download;
- deletion confirmation;
- connection status.

The panel is served by the phone runtime and can be opened through the tunnel URL. It is not automatically an embedded ChatGPT popup. Native in-chat UI is a separate Apps SDK/MCP Apps integration and must be validated against the target ChatGPT client before claiming support.

## 7. Failure handling

- Missing storage permission: report the exact Termux storage setup command.
- Invalid token: return HTTP 401 without leaking path or secret.
- Out-of-scope path: deny after canonical path resolution.
- Oversized file or request: reject before reading/writing.
- Tunnel unavailable: local dashboard and MCP remain available on loopback.
- Android process suspended: user restarts the Termux service and tunnel.

## 8. Acceptance criteria

1. Installer runs on supported Termux ARM64 Python.
2. Runtime binds to loopback only.
3. All remote MCP and API requests reject missing/invalid bearer tokens.
4. Traversal and symlink escape tests are denied.
5. Read/write/create/copy/move/delete tests pass inside the allowlist.
6. Delete without confirmation is denied.
7. Dashboard works on mobile viewport and requires a token for data operations.
8. No secret is written to Git or logs.
9. Live phone/tunnel/MCP verification is recorded separately from CI.
