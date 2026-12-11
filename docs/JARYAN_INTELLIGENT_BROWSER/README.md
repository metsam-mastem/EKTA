# JARYAN Intelligent Browser Runtime (JBR)

**Version:** 0.1.0  
**Status:** MVP implementation slice  
**Parent:** EKTA Runtime / EKTA Studio  
**Deployment target:** Android PWA companion, served by the existing local EKTA Runtime

## Purpose

JBR adds an Android-installable browser workspace to EKTA without replacing the existing Runtime, Plugin Orchestration, Android Forge, or Studio. The first slice is a practical PWA companion, not a new Chromium engine or a privileged Android browser.

## Implemented in this slice

- Installable PWA shell under `/jbr/`.
- Offline shell caching through a scoped Service Worker.
- External HTTP/HTTPS navigation in the device browser.
- Public GitHub repository inspection: repository metadata, recursive tree and text-file preview.
- Optional direct chat with an OpenAI-compatible model endpoint. Provider URL and model ID are stored locally; API key remains in page memory only.
- Read-only Plugin Orchestration inventory and workflow plan preview using existing EKTA APIs.
- Runtime health and PWA status.

## Explicitly not implemented

- Native Chromium/WebView browser engine or tab/process manager.
- Authenticated private-repository access, Git write operations or PR creation from the PWA.
- MCP client transport or arbitrary tool execution.
- Android Native Bridge, shell access, device control, background agents or model hosting.
- Production CORS policy, remote multi-user access or deployment.

These capabilities require separate security, capability-grant and adapter work. The PWA does not imply authorization.

## Run locally

From the repository root:

```bash
python -m pip install -e ".[dev]"
uvicorn ekta_runtime.api:app --app-dir runtime --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000/jbr/`. On Android, install the PWA from the browser menu when the runtime is reachable on the same device. Keep the service bound to loopback unless a separately reviewed authentication and network policy is added.

For Android local model access, configure an OpenAI-compatible endpoint reachable from the browser. The provider must allow the PWA origin through CORS. No credentials are persisted by JBR.

## Architecture boundaries

- EKTA Git repository remains canonical.
- Existing Runtime owns HTTP serving and canonical knowledge APIs.
- Existing Plugin Orchestration owns plugin inventory and plan-only workflow evaluation.
- Android Forge remains the native application packaging/build path.
- JBR owns only its browser-facing PWA experience and client-side integrations.

## Acceptance criteria

- `GET /jbr/` serves the PWA.
- Manifest and Service Worker are served with correct MIME types.
- Service Worker caches only same-origin JBR shell assets; it does not cache API responses or third-party content.
- Public GitHub repository metadata/tree/text previews work when network access and GitHub rate limits permit.
- Plugin inventory and plan preview call existing EKTA APIs; no tool code executes.
- Model connection errors are surfaced without leaking API keys to persistent storage.
- Mobile layout remains usable at narrow viewport widths.

## Maturity

PWA shell and integration code are implemented in the feature branch. Android device installation, real local-model interoperability, offline browser testing, and end-to-end Android validation remain pending until run on a device.
