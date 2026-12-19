# JARYAN CRX — Capability Recovery Exchange

**Document ID:** JARYAN-CRX-ARCH-0001  
**Version:** 0.1.0  
**Status:** FOUNDATION IMPLEMENTED / EXECUTION NOT IMPLEMENTED  
**Host:** EKTA | **Runtime:** Hybrid | **Autonomy target:** bounded automatic planning

## Purpose
CRX plans recovery routes when a required capability or adapter is unavailable, incompatible, over budget, or constrained. It composes existing EKTA authorities rather than introducing parallel registries.

CRX is not a mechanism for bypassing provider limits, access controls, licensing, authentication, payment, or safety policy. A blocked decision remains blocked until a legitimately authorized route exists.

## Existing authority reuse

| Concern | Canonical authority | CRX responsibility |
|---|---|---|
| Tool/plugin identity | `orchestration/plugins.yml` | Read-only discovery |
| Capability resolution | `runtime/ekta_runtime/capability_continuity.py` | Request normalization and plan envelope |
| Workflow planning | Plugin Orchestration | Consume compatible plans; no duplicate DAG planner |
| Execution capabilities | `execution-lab/execution-capabilities.json` | Reference declared interfaces |
| Approval and autonomy | `docs/EKTA_STUDIO/SELF_EVOLUTION_GOVERNANCE.md` | Enforce approval boundaries |
| Evidence | EKTA evidence/provenance contracts | Attach revision and result evidence |
| Workbench adapters | `docs/UNIVERSAL_WORKBENCH/` | Reuse adapter contracts |

## Lifecycle
`INTAKE → NORMALIZE → DISCOVER → FILTER → RANK → PLAN/BLOCK → AUTHORIZE → EXECUTE → VERIFY → RECORD`

The 0.1.0 runtime slice implements request validation, resolver delegation, and PLAN/BLOCK. It does not execute tools, grant permissions, install packages, create workers, or publish artifacts.

## Autonomy model
- Autonomous: read-only discovery, deterministic compatibility filtering, plan generation, local schema validation, evidence formatting.
- Explicitly authorized: bounded process execution, network access, writing project files, remote worker dispatch.
- Separate approval required: secret access, account changes, paid services, hardware control, publication, deployment, release, merge, policy changes, destructive operations.

The requested `auto` setting applies only inside the allowed autonomous envelope. It cannot elevate EKTA's L0–L4 governance or override approval requirements.

## Runtime contract
Inputs are validated against `schemas/jaryan-crx-request.schema.json`. The planner delegates candidate selection to the existing ECCS resolver. Outputs conform to `schemas/jaryan-crx-plan.schema.json`.

A `resolved` plan means only that a candidate passed declared metadata checks. It is not proof of health, authorization, reachability, execution, or successful recovery.

## Acceptance criteria
1. Invalid requests fail closed with a diagnostic.
2. Candidate selection delegates to ECCS; no second resolver is introduced.
3. Trust, availability, capability, permissions, platform, offline and exclusion checks remain deny-by-default.
4. A resolved plan explicitly states that execution has not started.
5. No eligible candidate returns a blocked plan.
6. Plan output is deterministic for the same normalized inputs.
7. No secrets are stored in request or plan records.
8. No merge, release, deployment or publication is performed by CRX.

## Delivery phases

| Phase | Scope | State |
|---|---|---|
| CRX-0 | Contracts, plan wrapper, validator, tests, CI | PASS — GitHub Actions run 50439068297 |
| CRX-1 | Canonical plugin registry projection and registry-backed planning | IMPLEMENTED ON FEATURE BRANCH; CI verification pending |
| CRX-2 | Health probes and constraint telemetry | PROPOSED |
| CRX-3 | Job ledger, bounded retries, cancellation and checkpoints | PROPOSED |
| CRX-4 | Isolated local worker adapters | PROPOSED |
| CRX-5 | Enrolled remote workers and hybrid routing | PROPOSED |
| CRX-6 | Workbench UI, observability and recovery drills | PROPOSED |

## Security and non-goals
Repository content and model-generated plans are untrusted. Adapter metadata cannot grant itself permissions. The execution broker must independently authenticate the actor, re-check grants, pin adapter versions and inputs, enforce resource/network/filesystem limits, and capture evidence.

CRX must not evade provider rate limits or access controls. It must honor `Retry-After`, licensing, account quotas, user approvals and target-specific restrictions.

## Evidence status
Source changes on this branch are not yet CI-validated. CI results must be attached to the exact commit before any status is promoted to PASS. Main branch remains unchanged.


## CRX-1 registry projection

The first registry adapter reads `orchestration/plugins.yml` through
`load_plugin_registry()` using YAML safe loading. It projects plugin metadata
into the candidate contract consumed by ECCS. It does not import plugin code,
invoke commands, or modify the source registry.

`build_plan_from_registry(request, registry_path)` replaces any candidates
supplied by the caller with the canonical registry projection. This prevents
request payloads from injecting trusted adapter metadata.

Trust and offline support are not inferred:
- `trusted` is true only when the registry explicitly declares
  `trust_level: verified`.
- `offline` is true only when the registry explicitly declares `offline: true`.
- Only registry entries with `status: available` are eligible for the
  availability check; other statuses remain non-eligible.
- Duplicate plugin identifiers and malformed records fail closed.

The current canonical registry does not yet explicitly declare verified trust
or offline support for its available entries. Registry-backed plans therefore
remain blocked until those declarations are reviewed and added through the
normal EKTA governance process. This is intentional; the adapter does not
promote metadata-only availability into execution authorization.


## CRX-1.2 execution capability catalog discovery

CRX now reads `execution-lab/execution-capabilities.json` as a separate,
descriptive source through `load_execution_capability_catalog()`. The loader
uses JSON parsing and validates the document against the canonical
`schemas/execution-capability-catalog.schema.json` using JSON Schema Draft
2020-12. `find_execution_capabilities()` provides exact-ID lookup.

This catalog is deliberately not merged into the plugin candidate list:
- Plugin registry entries describe integration candidates and their declared
  constraints.
- Execution capability entries describe repository interfaces, side effects,
  approval requirements and verification evidence.
- `IMPLEMENTED` does not mean `VERIFIED`; the catalog's verification status
  remains authoritative and is preserved as-is.
- A capability catalog record does not grant permission to invoke its target.

The adapter remains read-only. No plugin code, CLI command, subprocess, HTTP
request or hardware operation is invoked during discovery.
