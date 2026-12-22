# JBR — Architecture and Integration Contracts

**Status:** IMPLEMENTED MVP SLICE / EXTENSIONS PROPOSED

## Component topology

```text
Android Browser (host browser)
  └── JBR PWA (/jbr/)
       ├── Navigation launcher ──> external browser tabs
       ├── GitHub public reader ──> api.github.com (read-only)
       ├── AI client ──> user-configured OpenAI-compatible endpoint
       ├── Plugin inventory ──> EKTA GET /api/v1/plugins
       ├── Workflow preview ──> EKTA POST /api/v1/plugins/plan
       └── Offline shell ──> scoped Service Worker cache

EKTA Runtime (existing FastAPI process)
  ├── canonical knowledge and workspace APIs
  ├── Plugin Orchestration (registry + plan-only)
  └── JBR static asset mount
```

## Contracts

| Surface | Contract | Authority / restriction |
|---|---|---|
| PWA | `/jbr/` | Static client; no privileged browser APIs |
| Health | `GET /health` | Existing Runtime |
| Plugin catalog | `GET /api/v1/plugins` | Existing registry; read-only |
| Workflow preview | `POST /api/v1/plugins/plan` | Existing planner; caller cannot self-assert grants; all capabilities remain ungranted and execution disabled |
| GitHub | Public REST API | Unauthenticated read-only; rate-limited |
| Model | OpenAI-compatible `POST /v1/chat/completions` | User-configured endpoint; direct browser request |
| Offline | Service Worker cache `jbr-shell-v0.1.0` | Same-origin static shell only |

## Security invariants

1. No GitHub token or model API key is stored in localStorage or IndexedDB.
2. Model key is held only in page memory; clearing/reloading the page removes it.
3. No shell, filesystem, native Android, device, or arbitrary plugin execution is exposed.
4. Plugin registry data is treated as untrusted display data; it is not executable.
5. Workflow preview sends no caller-asserted grants or approvals.
6. Only HTTP and HTTPS external navigation is accepted.
7. Service Worker does not cache API responses, credentials, or cross-origin data.
8. Runtime remains loopback-bound by default. LAN exposure requires separate authentication, CSRF, origin, rate and audit controls.

## Known limitations

- The PWA cannot embed or control arbitrary sites as a native browser engine can; many sites prohibit iframe embedding.
- Public GitHub API calls are subject to unauthenticated rate limits.
- Direct model calls require provider CORS support and an endpoint reachable from the browser context.
- Offline mode covers the JBR shell only. GitHub, model and plugin APIs remain network/runtime dependent.
- Plugin orchestration currently plans but does not execute.
