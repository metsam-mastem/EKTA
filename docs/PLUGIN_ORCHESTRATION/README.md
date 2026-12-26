# EKTA Plugin Orchestration — Registry, Policy and Workflow Control Plane

**Status:** IMPLEMENTED planning foundation; execution adapters remain gated  
**Date:** 2026-12-09

## 1. Purpose

Plugin Orchestration coordinates optional tools, plugins, agents and external engineering engines through one capability-aware control plane. It is the operational bridge between EKTA's knowledge core and specialist tools.

It complements the existing workstream orchestrator:
- Workstream orchestration coordinates repository-level projects, PRs, dependencies and acceptance gates.
- Plugin orchestration coordinates callable capabilities, tool versions, permissions, workflow tasks, events and evidence.
- HES supplies hardware engineering modules and lifecycle requirements.
- EKTA Studio provides the user-facing workbench and API surface.

These are related but distinct responsibilities.

## 2. Control-plane architecture

```mermaid
flowchart TB
  USER[Human / Agent / Workbench]
  PLAN[Workflow Planner]
  POLICY[Policy and Approval Gate]
  REG[Plugin and Adapter Registry]
  QUEUE[Job Queue / Scheduler]
  BUS[Event and Audit Stream]
  RUN[Execution Broker]
  EV[Evidence and Artifact Store]
  CORE[EKTA Knowledge Core]
  P1[Altium Adapter]
  P2[Proteus Adapter]
  P3[Arduino Adapter]
  P4[Raspberry Pi Adapter]
  USER --> PLAN
  PLAN --> POLICY
  POLICY --> REG
  REG --> QUEUE
  QUEUE --> RUN
  RUN --> P1
  RUN --> P2
  RUN --> P3
  RUN --> P4
  RUN --> BUS
  BUS --> EV
  EV --> CORE
```

The registry, policy checks and workflow planner are being established first. External adapter execution remains disabled until its tool-specific research, security review, capability grants and tests are complete.

## 3. Plugin manifest

Every plugin/adapter descriptor must include stable plugin ID and semantic version; display name, owner, description and license; plugin kind and maturity/status; supported OS/architecture and tool version constraints; declared capabilities and required permissions; input/output schema references; dependencies and compatibility constraints; execution mode and isolation boundary; health, timeout, cancellation and error behavior; provenance, signature/checksum and evidence policy.

A manifest is declarative metadata. It is not executable code and cannot grant itself permissions.

## 4. Capability model

Capabilities are explicit and deny-by-default: DISCOVER, INSPECT, VIEW, IMPORT, EXPORT, EDIT, BUILD, SIMULATE, TEST, FLASH, DEVICE_CONTROL, MEASURE and PUBLISH.

High-impact capabilities (EDIT, FLASH, DEVICE_CONTROL, PUBLISH, unrestricted shell/network) require separate approval and a bounded target. BUILD and SIMULATE are still sandboxed and resource-limited. No plugin can widen its own grant.

## UAPGE Website Generation Workflow

The declarative workflow at `orchestration/workflows/uapge-website-generation.json` demonstrates the shared plan-only control plane. It first inspects canonical registry files through `ekta.knowledge.core`, then resolves a read-only atlas context through `uapge.website.context`, and finally requests `BUILD` from `uapge.website.generator`. Both UAPGE manifests are deliberately `registered` with `manual_handoff`, not `available`; the planner must block context and generation tasks until reviewed execution adapters exist. The resolver is independently callable through the UAPGE CLI. No plugin code is executed by planning.

## 5. Workflow model

A workflow is a versioned DAG of tasks. Each task declares task ID, plugin ID and requested capability; immutable input references and expected revision; dependency task IDs; timeout/resource budget; approval requirement; output schema and evidence contract.

The planner checks missing plugins, unsupported capabilities, unresolved dependencies and cycles. It emits deterministic execution waves; tasks in the same wave are independent. The planner does not run code.

## 6. Orchestration lifecycle

REGISTER → VALIDATE → PLAN → AUTHORIZE → QUEUE → EXECUTE → OBSERVE → VERIFY → RECORD

Every job records plugin/version, workflow revision, task graph, actor, granted capabilities, approvals, inputs, outputs, logs, status and evidence hashes.

## 7. Parallel execution rules

Parallelize independent, read-only research, project inspection, static checks and isolated simulations. Serialize shared-file writes, canonical registry changes, firmware flashing, hardware power/control, calibration and publishing. Resource and device locks prevent concurrent conflicting operations.

## 8. Security and supply-chain controls

No arbitrary dynamic imports from manifest values. No plugin code executes merely because a manifest exists. Trust only reviewed, pinned adapters installed through a controlled mechanism. Run untrusted tools in a sandbox/container/VM with explicit filesystem and network policy. Verify plugin provenance, signature/checksum, license, dependencies and vulnerability status. Keep secrets in an OS credential store or external secret manager; never in Git or model context. Use path allowlists, symlink containment, process/time/resource limits and cancellation. Treat tool output as untrusted data. Record immutable audit events for approvals, denials, starts, completions, failures and cancellations.

## 9. Current implementation boundary

Implemented in this slice: declarative plugin registry format; registry validation and safe loading; workflow DAG validation and deterministic parallel-wave planning; capability and plugin status checks; read-only runtime API for registry and plan preview; deterministic static plugin registry evaluation (schema, policy, dependency and schema-path checks). The evaluator does not execute plugins or verify external evidence.

Not implemented / not enabled: arbitrary third-party plugin installation or code loading; persistent distributed queue or event bus; container sandbox and remote workers; real Altium/Proteus/Arduino/Raspberry Pi adapter execution; device flashing, GPIO actuation, energizing or physical measurement; signature verification and full software bill of materials.

## 10. Extension roadmap

1. Read-only registry and deterministic planner (this slice).
2. SQLite job ledger, cancellation and event journal.
3. Trusted in-process adapters for read-only inspection.
4. Isolated subprocess/container execution broker.
5. Simulation and build-only adapter pilots.
6. Human approval and hardware/device lock service.
7. Remote workers and federated plugin catalog.
8. Signed packages, SBOM, policy attestations and compatibility certification.

## 11. API

- GET /api/v1/plugins — registry inventory and capability summary.
- POST /api/v1/plugins/plan — validate and preview a workflow DAG; no code executes.

Future endpoints for jobs, approvals, events and evidence require separate security and persistence work.

## 12. Relationship to existing orchestration

Do not replace orchestration/WORKSTREAMS.yml, existing PR governance, or the current EKTA Studio adapter contract. This plugin control plane references and extends those systems through explicit versioned contracts.

## 14. JARYAN Plugin Autopilot expansion

The selected capability families are now mapped into the existing control plane without creating a parallel registry:

- [JARYAN Autopilot architecture](JARYAN_AUTOPILOT_ARCHITECTURE.md)
- [Capability catalog](JARYAN_CAPABILITY_CATALOG.yml)
- [Integration matrix](INTEGRATION_MATRIX.md)
- [Adapter contract](ADAPTER_CONTRACT.md)
- [Execution roadmap](EXECUTION_ROADMAP.md)
- [Plugin Registry Evaluator](PLUGIN_EVALUATOR.md)

The catalog records installed skills and capability families as `skill_guidance` / `manual_handoff` until a real adapter is implemented and validated. It does not claim that a skill name is an executable API. Execution remains deny-by-default and requires the canonical manifest/workflow schemas, adapter health, exact version pinning, and an external policy grant.

The initial Termux Bridge hardening work is tracked in the separate implementation branch. The bridge is a restricted filesystem adapter, not an unrestricted phone shell.

## 13. Machine-readable workflow contract

Workflow payloads can be validated against `schemas/plugin-workflow.schema.json`. This schema validates structure and basic references; the runtime planner separately validates dependency existence, cycle freedom, plugin status and capability policy. Schema validity does not authorize execution.

The API request body is validated against `schemas/plugin-workflow.schema.json` and includes workflow_id, version and tasks. Authorization fields are intentionally not accepted from the request body; the API currently has no authenticated grant service and therefore reports tasks as blocked pending authorization.
