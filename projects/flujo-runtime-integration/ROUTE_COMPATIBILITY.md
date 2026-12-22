# FLUJO API Route Compatibility Snapshot

**Basis:** `docs/api-reference/routes.md` and the matching route handlers in the supplied archive.  
**Route files in upstream inventory:** 317.

The upstream inventory explicitly warns that it lists handler exports, not a public stability guarantee or complete request schema. This matrix therefore records read-only paths and source-level response behavior only; it is not a complete OpenAPI contract.

| EKTA adapter operation | FLUJO route | Method | Source-grounded behavior |
|---|---|---|---|
| Runtime diagnostics | `/api/operations/status` | GET | Operations snapshot; owner/worker/local authorization varies by mode |
| List flows | `/api/flow` | GET | Returns saved flows after unlock gate |
| Read flow | `/api/flow/{id}` | GET | Individual flow lookup |
| Active runs | `/api/runs/active` | GET | Metadata-only active run projection; no prompt, messages or decrypted bindings |
| Human tasks | `/api/human-tasks` | GET | Waiting tasks; `?include=finished` includes recent finished tasks |
| Approval inbox | `/api/approvals` | GET | Metadata-only pending approvals; tool arguments are deliberately omitted |
| Flow model scope | `/api/flow/{id}/models` | GET | Models a flow can reach, including subflows/fallback policy members |

## Adapter implementation boundary

The included Python adapter implements only these GET operations. It does not expose flow creation, flow updates, tool execution, approval decisions, human-task answers, package installation, credential transfer, or administrative routes.

The adapter defaults to loopback-only access. Remote use requires explicit `allow_remote=True`, HTTPS and a bearer token. This is a client-side safety constraint, not a substitute for FLUJO owner authorization.

## Required before enabling writes

- Fetch the route handler for each intended write operation at the exact pinned source revision.
- Document request and response schemas, authorization scope, unlock behavior, idempotency and side effects.
- Add contract tests for rejection paths and approval-before-side-effect.
- Keep approval and identity policy in EKTA; never rely only on a model-generated decision.
