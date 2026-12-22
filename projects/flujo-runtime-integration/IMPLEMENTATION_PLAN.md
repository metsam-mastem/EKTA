# FLUJO Integration Implementation Plan

## Phase 0 — Source registration and reproducibility (implemented in this package)

- [x] Record archive checksum, inventory and package metadata.
- [x] Implement ZIP integrity/path/hash auditor.
- [x] Add unit tests for the auditor.
- [x] Record license and upstream identity.
- [ ] Obtain an archive tied to a verified upstream tag/commit.
- [ ] Generate SBOM and dependency/license inventory for the pinned revision.

## Phase 1 — Runtime baseline

- [ ] Provision isolated disposable environment using supported Node.js.
- [ ] Install dependencies from lockfile; record registry and install evidence.
- [ ] Run typecheck, lint, build and test suites.
- [ ] Run MCP process-boundary, conformance and security checks.
- [ ] Capture test logs, exit codes, source commit and artifact hashes.
- [ ] Reproduce documented security settings on a clean installation.

Acceptance: all required checks have evidence and no unresolved critical/high findings for the selected deployment profile.

## Phase 2 — Adapter contract and compatibility

- [x] Inspect exact API route inventory and selected read-only handler behavior.
- [ ] Generate versioned OpenAPI/JSON schemas for supported calls.
- [x] Implement loopback-first read-only client for health, flows, active runs, human tasks, approvals and flow model scope.
- [ ] Implement flow invocation, run polling, cancellation, timeout and idempotency (write-capable adapter remains disabled).
- [ ] Implement human-task answer/approval handoff without treating timeout as approval.
- [x] Add 12 synthetic adapter/archive tests.
- [ ] Add contract tests against a disposable FLUJO instance.

Acceptance: adapter passes positive, negative, timeout, replay and authorization tests.

## Phase 3 — EKTA integration

- [ ] Add adapter registration to the existing connector/orchestration registry.
- [ ] Add capability mapping and approval policy bindings.
- [ ] Add append-only execution ledger records with provenance.
- [ ] Add redaction, data classification and secret references.
- [ ] Add UI/CLI controls for start, inspect, approve, reject and cancel.
- [ ] Add operator recovery and backup/restore playbooks.

Acceptance: every external execution is traceable from EKTA intent to FLUJO run and back to validated evidence.

## Phase 4 — Deployment and commercial packaging

- [ ] Local-first single-operator package.
- [ ] Optional isolated worker profile.
- [ ] Offline documentation and source cache with checksum verification.
- [ ] Cost, quota and provider usage telemetry.
- [ ] Upgrade/rollback compatibility matrix.
- [ ] User acceptance and security sign-off.

Acceptance: release evidence bound to exact source, adapter, environment and artifact; no production status based only on source checks.

## Non-goals for 0.1.0

- Rewriting FLUJO.
- Copying all upstream source/media into EKTA Git history.
- Claiming multi-user support.
- Enabling public access by default.
- Auto-executing unreviewed MCP tools.
- Replacing EKTA canonical knowledge, memory or provenance.
