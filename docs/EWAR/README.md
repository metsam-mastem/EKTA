# EKTA Engineering Workbench & Automation Runtime (EWAR)

**Subsystem ID:** EWAR  
**Version:** 0.1.0  
**Status:** PARTIAL IMPLEMENTATION — capability discovery and loopback read-only invocation slice  
**Canonical repository:** `metsam-mastem/EKTA`

## Purpose

EWAR composes EKTA's existing workspaces, model gateway, plugin/agent registries, workflow planner, WBR, UAPGE and JARYAN Android Forge into one discoverable engineering work environment. It is an integration facade, not a second plugin registry, model gateway, scheduler, build engine, artifact store or knowledge database.

## Canonical subsystem ownership

| Capability | Canonical owner | EWAR responsibility |
|---|---|---|
| Workbench shell and workspace state | EKTA Studio / UWIA / Workspace | Unified entry point and workspace context |
| Model/provider selection | AI Platform Runtime / Model Gateway | Model task intake; never execution authorization |
| Plugin and tool identity | Plugin Orchestration | Read-only discovery and references |
| Agent identity | Agent Ecosystem | Agent capability discovery |
| Workflow DAG and dependency planning | Plugin Orchestration | Plan and status projection |
| Bounded artifact generation | EKTA Workbench Runner (WBR) | Invocation handoff and evidence display |
| Web/PWA scaffold and packaging | UAPGE | Target selection and generation handoff |
| Android project engineering | JARYAN Android Forge (JAF) | Environment/engine discovery and build handoff |
| Python runtime and package | EKTA Python Runtime | Python environment and project tooling |
| Evidence and source provenance | EKTA Evidence / Git | Exact revision, logs and digest references |

## Implemented vertical slice

The current EWAR increment adds:

- A stable capability catalog describing existing subsystem owners, operation maturity, invocation surfaces and side effects.
- A strict allowlist for read-only inspection operations: Python runtime doctor, Android Forge doctor/engine list and UAPGE engine list.
- Authenticated FastAPI endpoints at `/api/v1/ewar/capabilities` and `/api/v1/ewar/invoke`.
- Loopback-only access and fail-closed authentication; remote callers must use a reviewed SSH tunnel or private gateway that terminates locally. Direct public binding is not supported.
- Tests for discovery, safe invocation, unknown-operation rejection, write-operation denial, authentication and non-loopback rejection.

## Existing callable build surfaces

These are canonical subsystem entry points, not EWAR-owned duplicates:

| Target | Existing entry point | Current maturity |
|---|---|---|
| Python | `python -m pip install -e ".[dev]"`, `ekta` | Runtime package exists; isolated per-project build worker not implemented |
| Android | `jaf doctor`, `jaf engines list`, `jaf project validate`, `jaf project init` | Local scaffold and validation; real Gradle/APK build not implemented |
| ZIP | `ekta-wbr-mcp`, `POST /api/v1/wbr/jobs` | Bounded UTF-8 text-file ZIP with manifest and SHA-256; not a general project ZIP builder |
| Web/PWA | `uapge engines`, `uapge validate`, `uapge generate` | Deterministic scaffold generation; not production build/deployment |
| Workflow | Plugin Orchestration registry/planner | Discovery and DAG planning; no general-purpose worker scheduler |

An adapter listed as `PARTIAL`, `CANDIDATE`, `NOT_IMPLEMENTED` or `NOT RUN` must not be presented as a working build route.

## Local operation

Install the existing EKTA Python package in the repository environment, then run:

```bash
python -m pip install -e ".[dev]"
ekta-ewar capabilities
ekta-ewar invoke android_forge.doctor
```

For the local HTTP facade, set `EWAR_API_TOKEN` to a random secret of at least 32 characters and start the existing API bound to loopback:

```bash
export EWAR_API_TOKEN="<high-entropy-local-secret>"
uvicorn ekta_runtime.api:app --host 127.0.0.1 --port 8000
```

## API contract

All requests require `Authorization: Bearer <EWAR_API_TOKEN>`, where the configured token is at least 32 characters and is stored outside Git.

```http
GET /api/v1/ewar/capabilities
POST /api/v1/ewar/invoke
Content-Type: application/json

{
  "operation_id": "android_forge.doctor",
  "arguments": {}
}
```

The invocation API rejects arbitrary shell commands, unknown operation IDs, arguments for no-argument inspection operations and write operations. Its result uses `INSPECTED`, not `PASS`, because environment discovery is not a build acceptance test.

## Runtime profiles

- **Offline:** EWAR and existing workers execute locally. Model inference is local or omitted. Dependencies, SDKs and model weights must already be cached.
- **Hybrid:** local workspaces and artifacts remain canonical. Remote inference or workers require explicit destination allowlists, data classification and approval.
- **Online:** private authenticated control plane and isolated remote workers. This profile is an architecture target, not a currently validated deployment.

## Security invariants

1. Default-deny; a catalog entry is not an execution grant.
2. Model-generated plans are untrusted input.
3. No arbitrary shell, package installation, network egress or filesystem writes through the EWAR invocation API.
4. Remote invocation is not direct public exposure; loopback API access may be carried through an authenticated SSH tunnel.
5. Build workers must use disposable workspaces, fixed adapter commands, resource limits, cancellation and egress denial.
6. Credentials, signing keys, model weights and private artifacts do not belong in Git.
7. No operation receives `PASS` without exact-revision acceptance evidence.

## Implementation roadmap

| Stage | Scope | Exit evidence |
|---|---|---|
| EWAR-01 | Capability discovery and safe local invocation | Focused tests and exact-head CI |
| EWAR-02 | Workspace-bound task context and invocation envelope | Schema tests, revision and digest binding |
| EWAR-03 | Durable WBR job ledger and queue integration | SQLite migration, idempotency, cancellation and recovery tests |
| EWAR-04 | Python build worker | Isolated wheel/sdist build, tests, SBOM and artifact digest |
| EWAR-05 | ZIP/portable project packager | Safe file allowlist, symlink/path traversal tests, reproducible archive |
| EWAR-06 | Android Forge Gradle adapter | SDK/Gradle doctor, isolated debug APK build, APK hash and clean-host evidence |
| EWAR-07 | Remote worker gateway | Mutual authentication, signed job envelope, egress policy and replay protection |
| EWAR-08 | Workbench UI and automation board | Human/AI shared task identity, job state, approvals and evidence views |

Do not activate subprocess/container execution until the execution-adapter ADR, threat model, sandbox, resource controls and adversarial tests are accepted.

## Evidence status

- Capability facade source: IMPLEMENTED in this branch.
- Focused tests: added; execution NOT RUN in this operation.
- API registration and repository CI: pending.
- Real Python wheel build, Android APK build, general ZIP build: NOT RUN.
- Offline/hybrid/online end-to-end: NOT RUN.


## Persistent Project Execution integration

[Persistent Project Execution (PPE)](../CONTINUOUS_EXECUTION/README.md) is a cross-session capability composed from existing EKTA owners. EWAR provides the governed discovery/operator integration surface; it does not own the PPE run ledger, workflow scheduler, agent registry, memory store or artifact repository.

Ownership and overlap decisions are recorded in the [PPE repository coherence crosswalk](../CONTINUOUS_EXECUTION/REPOSITORY_COHERENCE_CROSSWALK.md). Runtime status remains PROPOSED until the WBR ledger, UCM context adapter, resume coordinator, recovery tests and exact-head CI are implemented and evidenced.


PPE's first persistence increment is now represented by `runtime/ekta_runtime/wbr_ledger.py` and `tests/test_wbr_ledger.py` on the PPE feature branch. This is a local SQLite persistence library only; EWAR remains a read-only integration facade until the run API, operator controls and authorization path are implemented and tested.
