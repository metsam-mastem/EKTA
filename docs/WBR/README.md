# EKTA Workbench Runner (WBR)

**Document ID:** EKTA-WBR-0001  
**Version:** 0.1.0 foundation  
**Status:** IMPLEMENTED (bounded artifact-generation vertical slice); broader execution platform PROPOSED  
**Canonical repository:** `metsam-mastem/EKTA`

## Purpose

WBR converts a validated, model-authored task contract into a bounded execution request and returns a versioned artifact with digest-backed evidence. It is an execution subsystem integrated with EKTA Universal Workbench, Plugin Orchestration, Execution Lab, Runtime Modes, UAPGE and Android Forge. It is not a second plugin registry, policy authority, workflow engine or knowledge store.

## Current implementation boundary

The first vertical slice supports exactly one operation: `package_text_files`. A local stdio MCP adapter exposes `wbr_generate_artifact` and `wbr_inspect_artifact` to a local model host. Set `WBR_REMOTE_URL` and `WBR_API_TOKEN` to proxy those same tools to a remote WBR HTTPS API; without `WBR_REMOTE_URL`, the MCP tools execute locally. The MCP adapter itself opens no network listener. It accepts a bounded map of relative UTF-8 text paths to contents, writes a ZIP artifact, embeds a manifest, computes SHA-256 digests and returns an evidence envelope. The FastAPI router is mounted at `/api/v1/wbr/jobs` and requires a bearer token configured through `WBR_API_TOKEN` (minimum 32 characters).

It does **not** execute shell commands, compile arbitrary projects, install packages, run untrusted code, call model APIs, synchronize repositories, or publish artifacts. Those capabilities remain planned and must be introduced behind separately reviewed adapters and sandbox policies.

## Three runtime variants

- **Offline:** local model endpoint or deterministic task producer, local filesystem, local model weights, local package/image/model caches; no external network during execution.
- **Hybrid:** local execution and artifact storage with explicitly selected remote model inference or remote workers. Data egress is allowlisted and approval-bound.
- **Online:** remote model provider and remote execution workers through authenticated APIs. Private source transfer is explicit, scoped and auditable.

All variants share the task schema, artifact format, evidence envelope and capability vocabulary. They differ only through deployment profiles and replaceable model/executor adapters.

## Quick start (current vertical slice)

1. Install EKTA dependencies: `python -m pip install -e ".[dev]"`.
2. Set a random secret of at least 32 characters in `WBR_API_TOKEN`.
3. For a local MCP client, install `python -m pip install -e ".[wbr-mcp]"` and launch `ekta-wbr-mcp` (stdio; no network listener). For remote MCP clients, configure `WBR_REMOTE_URL` and `WBR_API_TOKEN` in the local MCP host environment so it proxies to WBR over HTTPS. For REST clients, set `WBR_API_TOKEN` and start the existing API: `uvicorn ekta_runtime.api:app --host 127.0.0.1 --port 8000`.
4. Submit a JSON task to `POST /api/v1/wbr/jobs` with `Authorization: Bearer $WBR_API_TOKEN`.
5. Retrieve the ZIP from `.ekta/wbr/artifacts/` on the execution host.

The API should remain loopback-bound until a reverse proxy, TLS, rate limits, credential rotation and remote-access policy are configured.

## Repository map

- `runtime/ekta_runtime/wbr.py`: validation, bounded bundle generation and authenticated API router.\n- `runtime/ekta_runtime/wbr_ledger.py`: SQLite-backed PPE run aggregate, append-only events, idempotency and digest-verified checkpoints; no task execution or worker scheduler.\n- `runtime/ekta_runtime/wbr_mcp.py`: local stdio MCP tools for artifact generation and inspection.
- `schemas/wbr-task.schema.json`: machine-readable task contract.
- `tests/test_wbr.py`: validation, path safety, digest and API tests.\n- `tests/test_wbr_ledger.py`: durable run persistence, idempotency, state transitions and checkpoint integrity/recovery tests (execution pending).
- `docs/WBR/ARCHITECTURE.md`: component and data-flow design.
- `docs/WBR/RUNTIME_PROFILES.md`: offline, hybrid and online requirements.
- `docs/WBR/OPEN_SOURCE_COMPONENTS.md`: free/open-source implementation options.
- `docs/WBR/SECURITY_AND_ACCEPTANCE.md`: threat boundaries and release gates.

## Status vocabulary

A generated ZIP can receive `PASS` only for the implemented packaging operation. This does not imply that source code compiled, tests passed, or the requested product is functionally correct. Each later worker must report its own command, environment, exit status, artifacts and evidence.


## Persistent run ledger increment

The PPE feature branch adds `WBRRunLedger` as a local SQLite persistence primitive for project-run aggregates. It validates records against `schemas/ppe/run-record.schema.json`, stores append-only run events, enforces legal run-state transitions, deduplicates submissions by idempotency key and verifies checkpoint digests on recovery. The ledger is not yet mounted in the WBR/EWAR API and does not provide leases, worker scheduling, model calls or general-purpose execution. Its tests must pass on the exact PR head before this increment is considered validated.
