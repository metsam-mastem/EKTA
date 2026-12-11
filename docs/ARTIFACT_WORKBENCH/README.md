# EKTA Artifact Workbench (AWB)

**Subsystem ID:** EKTA-AWB  
**Version:** 0.1.0  
**Status:** IMPLEMENTED FOUNDATION / VALIDATION PENDING  
**Parent:** EKTA Studio  
**Runtime entry:** `/assets/artifact-workbench/index.html`  
**Source:** `runtime/web/artifact-workbench/`

## Purpose

AWB is a local-first workspace for receiving, inspecting, editing, previewing and exporting AI-generated artifacts. It is designed to accept files produced by Claude Artifacts, Gemini Canvas and other code-generation environments without depending on their hosted workspaces.

AWB is an additive EKTA Studio capability. It does not replace EKTA Runtime, UAPGE, Git, the canonical knowledge graph, or an external IDE.

## 0.1 implementation boundary

Implemented in this slice:
- Import supported text files, directory selections and exported AWB JSON project packages.
- Store project files in browser IndexedDB.
- Edit the active file in a source editor.
- Preview a self-contained HTML file in a sandboxed iframe.
- Export and re-import a project as a portable JSON package.
- Download the active file.
- Installable PWA shell with static-asset offline caching.
- OpenAI-compatible chat-completions gateway connector; endpoint/model configuration is stored locally, API key remains in page memory only.

Not implemented:
- Native Claude or Gemini account/session import.
- Automated extraction from private artifact URLs.
- ZIP import/export.
- Full multi-file browser preview and dependency installation.
- Git commit/push or remote repository write.
- Backend model proxy, secret vault, OAuth or multi-user access control.
- Production-grade code execution, terminal, build pipeline or deployment.

## Security model

- Imported files are untrusted data.
- Preview uses an iframe with `sandbox="allow-scripts"` and no `allow-same-origin`, forms, popups or top-navigation capability. This is a browser isolation layer, not a hardened hostile-code execution environment; untrusted projects must not be treated as safe production workloads.
- Preview CSP denies fetch/XHR/WebSocket connections, external scripts, objects, forms and base URL changes. It does not claim to prevent every possible navigation or browser side channel.
- The model connector uses an explicitly configured OpenAI-compatible gateway. The browser never persists the API key; it remains in page memory and is cleared on reload.
- Gateway CORS, authentication, rate limiting, provider credentials and outbound-data policy remain the gateway operator's responsibility.
- Do not import secrets or sensitive data into prompts.
- Browser storage is local to the browser profile and is not encrypted secret storage.

## Supported intake formats

HTML, CSS, JavaScript/TypeScript source, JSON, Markdown, plain text, SVG, XML, YAML, Python source, TOML, CSV and shell source. These are stored as text. Binary assets and ZIP archives are not supported in 0.1.

## Model compatibility

The connector speaks the OpenAI-compatible `POST /chat/completions` contract. Claude and Gemini can be reached only through a separately configured compatible gateway (for example, a self-hosted LiteLLM deployment) or another endpoint that implements this contract. Native vendor authentication and browser-side vendor SDKs are deliberately excluded.

## Run

With the EKTA FastAPI runtime running, open:

`http://127.0.0.1:8000/assets/artifact-workbench/index.html`

The PWA service worker requires HTTP(S); opening the HTML directly using `file://` does not provide service-worker offline caching. IndexedDB storage may still be browser-dependent under file URLs.

## Verification status

The source has been added on a feature branch. Automated tests, browser isolation checks, model gateway interoperability and offline reload checks must be run before this subsystem is considered validated.