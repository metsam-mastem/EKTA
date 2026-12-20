# AI Worker Integration Boundary

**Document ID:** EKTA-AIPR-WORKER-0001  
**Version:** 0.1.1  
**Status:** INTEGRATION PROFILE; no worker runtime or scheduler implemented

## Canonical ownership

This document does not establish a second Worker Contract. It defines how AI inference and agent tasks bind to EKTA's existing execution authorities.

- General job lifecycle, worker isolation and result evidence: [HES Hardware Worker Contract](../HARDWARE_ENGINEERING/WORKER_CONTRACT.md), reused as the current cross-domain execution baseline where applicable.
- Processing-engine identity, dependency and maturity: [Processing Engine Architecture](../PROCESSING_ENGINE_ARCHITECTURE.md) and its existing schema/catalog.
- Tool registry, capability grants, deterministic workflow planning and approval boundary: [Plugin Orchestration](../PLUGIN_ORCHESTRATION/README.md).
- Runtime deployment and local/remote provider boundaries: [Runtime Modes Architecture](../RUNTIME_MODES/ARCHITECTURE.md).
- Agent profiles and task definitions: existing Agent Ecosystem and `schemas/agent-task.schema.json`.

## AI-specific worker profiles

| Worker profile | Input | Output | Initial permission profile |
|---|---|---|---|
| Inference Worker | Normalized model request | Model response and usage | Provider invocation only |
| Embedding Worker | Text/document chunks | Vector payload and model provenance | Local compute or explicitly approved provider egress |
| Retrieval Worker | Query and scoped corpus | Ranked evidence with source references | Read-only |
| Evaluation Worker | Dataset, model output and rubric | Scores, failures and trace | Read-only dataset access |
| Document Worker | File reference and extraction profile | Structured extraction candidates | Read-only source access |
| Multimodal Worker | Typed media reference and task profile | Typed media result and provenance | Explicit media access and resource budget |
| Agent Task Worker | Approved agent task and scoped tool grants | Task result and evidence envelope | Tool grants remain external and least-privilege |

## Job and result envelope

Reuse `schemas/agent-task.schema.json` for agent task intent and existing plugin workflow schemas for DAG planning. A dispatched job must additionally bind immutable input digests, provider/worker version, exact target, permission grant reference, timeout/resource budget, workspace allowlist, idempotency key, cancellation policy, acceptance criteria and evidence obligations. The result must preserve the existing PASS / FAIL / NOT RUN / BLOCKED / CANCELLED semantics.

## Required execution sequence

`SUBMIT → VALIDATE → AUTHORIZE → SCHEDULE → ISOLATE → EXECUTE → COLLECT → VERIFY → RECORD`

The current Plugin Orchestration implementation stops at planning and preview. It does not execute external code. No AI Worker Factory, distributed queue, subprocess sandbox, container runner, remote worker or autonomous tool executor is claimed by this package.

## Security invariants

- Model output never grants its own permissions.
- Deny by default; tool permissions are issued by the existing policy authority.
- Provider locality and data-egress policy are checked before model invocation.
- Worker execution requires external authorization, isolated workspace, resource limits, cancellation and evidence capture.
- Publishing, deployment, merge, deletion, payment, credential mutation and device actuation remain approval-gated.
- Untrusted task payloads, model outputs and tool results are validated before use.

## Acceptance gate

A worker profile remains PROPOSED until an implementation is registered in the existing processing/plugin catalogs and passes schema, authorization-denial, isolation, timeout, cancellation, idempotency, provenance and exact-revision CI tests. Documentation and registry entries alone are not executable capability.
