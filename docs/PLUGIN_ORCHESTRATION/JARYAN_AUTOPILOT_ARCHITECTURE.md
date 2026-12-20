# JARYAN Plugin Autopilot — Integration Architecture

**Version:** 0.1.0  
**Status:** Architecture baseline; adapter execution is staged  
**Repository:** EKTA  
**Execution profile:** Local-first, capability-scoped, approval-gated

## 1. Purpose

Integrate the user's selected plugin, skill, reverse-engineering, research, evaluation, packaging and control-plane capabilities into EKTA's existing Plugin Orchestration subsystem. The goal is a single governed workflow for discovering capabilities, researching their behavior, reconstructing permitted functionality, implementing modules, evaluating them, packaging them and maintaining traceable evidence.

This document extends the existing Plugin Orchestration control plane. It does not create a second plugin registry, replace `orchestration/WORKSTREAMS.yml`, or merge independently governed EKTA projects into one codebase.

## 2. Scope

Included capability families:

- Plugin Autopilot: repository discovery, workflow extraction, runtime compatibility, permissions, privacy, evaluation and submission readiness.
- Plugin Creator / Creator Plus: plugin and MCP app authoring, validation, packaging and controlled release preparation.
- GPT-to-Plugin: source intake, intent preservation, skill decomposition and manifest generation.
- Plugin Eval: skill/plugin quality evaluation, scenario benchmarks, budget analysis and regression measurement.
- Universal Plugin Installer: untrusted candidate inspection, compatibility checks and controlled preparation.
- Personal Control Plane: routing durable knowledge, actions, events, monitoring, team work, mail and files to their proper connected systems.
- JARYAN REA Lab / Reverse Engineering Lab: authorized product investigation and clean-room capability reconstruction.
- Engineering Atlas Research: source-backed engineering research, evidence records, architecture and decision support.

## 3. System boundaries

```mermaid
flowchart TB
  U[User / EKTA Studio]
  IN[Intake and Intent Resolver]
  DISC[Capability Discovery]
  REA[Evidence and Clean-room Research]
  DESIGN[Architecture and Contract Builder]
  REG[EKTA Plugin Registry]
  POLICY[Policy Decision Point]
  APPROVAL[Human Approval]
  PLAN[Workflow DAG Planner]
  BROKER[Execution Broker]
  EVAL[Plugin Eval and Regression]
  PACK[Packaging and Provenance]
  AUDIT[Audit and Evidence Ledger]
  U --> IN --> DISC
  DISC --> REA --> DESIGN --> REG
  REG --> POLICY
  POLICY -->|low-risk read-only| PLAN
  POLICY -->|write / network / device / publish| APPROVAL
  APPROVAL --> PLAN
  PLAN --> BROKER --> EVAL --> PACK
  BROKER --> AUDIT
  EVAL --> AUDIT
  PACK --> AUDIT
```

The registry describes capabilities; it does not execute them. The policy decision point authorizes a bounded action; the execution broker enforces the grant. Approval must be recorded outside model-generated arguments and cannot be self-asserted by a plugin.

## 4. Capability lifecycle

`INTAKE → DISCOVER → INSPECT → RESEARCH → SPECIFY → REGISTER → PLAN → AUTHORIZE → EXECUTE → EVALUATE → PACKAGE → RELEASE_REVIEW → RECORD`

Every transition produces a typed record with source references, artifact hashes, version, status and evidence. A failed gate returns the task to the appropriate earlier stage; it must not be relabeled as success.

## 5. Shared contracts

Reuse the existing schemas:

- `schemas/plugin-manifest.schema.json`
- `schemas/plugin-workflow.schema.json`

Required invariants:

1. Stable `plugin_id` and semantic version.
2. Declared capabilities and permissions; deny by default.
3. Explicit execution mode and maturity.
4. Input/output schemas and bounded resource budgets.
5. Dependency and compatibility declarations.
6. Source provenance, license and immutable artifact hashes.
7. Explicit timeout, cancellation, retry and idempotency behavior.
8. Audit events for authorization, denial, start, completion, failure and cancellation.
9. Human approval for filesystem writes, repository mutations, external network writes, device control, flashing, deletion, payment and publication.
10. No arbitrary shell, dynamic import or code execution from registry metadata.

## 6. Adapter strategy

Adapters are provider-independent wrappers around declared capabilities. Each adapter must expose:

- `discover()`: metadata only.
- `inspect()`: read-only capability and compatibility report.
- `plan()`: deterministic plan preview; no side effects.
- `execute()`: only after an externally verifiable grant.
- `evaluate()`: contract, scenario and regression results.
- `revoke()`: stop active work and invalidate grants.
- `health()`: readiness, dependency and runtime state.

An adapter must not claim that a named ChatGPT plugin or skill can be invoked as an API unless a real connector/tool is available and its contract has been inspected. Installed skill instructions are workflow guidance, not proof of an executable service endpoint.

## 7. Execution classes

| Class | Examples | Default policy |
|---|---|---|
| R0 — metadata | list tools, inspect manifests, read docs | automatic |
| R1 — bounded read | inspect repo, read files, research public docs | automatic within source scope |
| R2 — local mutation | create branch, add files, modify tests | explicit task authorization; branch isolation |
| R3 — external mutation | open PR, change issues, upload package | approval gate |
| R4 — privileged/device | shell, secrets, Android data, flashing, GPIO, power | disabled unless a dedicated reviewed adapter and per-action approval exist |
| R5 — release | merge, publish, deploy, payment | separate explicit approval at point of action |

## 8. Security model

Use the EKTA Plugin Orchestration security model as the canonical baseline. Additionally:

- Separate identity, authentication, authorization and device trust.
- Treat tool output, web pages, repository files and manifests as untrusted data.
- Keep secrets out of Git, logs, model context and ordinary file roots.
- Pin plugin versions and artifact hashes; record licenses and provenance.
- Restrict network egress and filesystem roots per adapter.
- Enforce resource/time/concurrency limits and cancellation.
- Prevent symlink/path traversal and time-of-check/time-of-use escapes.
- Use isolated subprocess/container execution for untrusted code.
- Require explicit approvals for destructive or externally visible actions.
- Preserve audit history and support credential revocation.

## 9. Product surfaces

- EKTA Studio: primary project/workbench interface.
- JARYAN Termux Bridge: phone-side local file capability with restricted workspace.
- MCP: machine interface for compatible clients.
- Web dashboard: standalone mobile responsive surface.
- Native ChatGPT app UI: separate integration; requires supported host, app registration, MCP Apps/Apps SDK implementation and client-side verification. It cannot be inferred from a generic MCP endpoint.

## 10. Non-goals

- Installing every available plugin automatically.
- Treating all plugins as one executable runtime.
- Copying proprietary implementation or assets during reverse engineering.
- Bypassing platform policies, Android permissions or account entitlements.
- Automatically merging, publishing, deploying or exposing device services.
- Claiming exhaustive support before adapter-level tests exist.

## 11. Acceptance criteria

- Registry entries validate against the canonical schema.
- Workflow plans are deterministic and reject missing dependencies and cycles.
- No execution occurs during discovery, inspection or plan preview.
- Unauthorized write/network/device/release actions are denied.
- Every adapter has positive, negative and edge-case scenarios.
- Provenance, license, version, hashes and evidence are retained.
- Security tests cover path escape, secret exposure, token leakage, origin validation, authorization bypass, replay and cancellation.
- Real-device and host-client compatibility are reported separately from CI.
