# JARYAN Creative Studio — System Architecture

**Revision:** 0.1.0  
**Status:** PROPOSED architecture baseline

## 1. Architectural decisions

- Additive EKTA subsystem under `projects/jaryan-creative-studio/`.
- Reuse existing Agent Ecosystem, Plugin Orchestration, EKTA Studio adapter conventions, ICI intake and CAEA knowledge links.
- Modular monolith for initial control-plane services; external media engines remain replaceable adapters.
- Hybrid topology with local-first project metadata and storage; remote execution is optional and policy-gated.
- PLAN_ONLY by default; no implicit execution, installation, billing, publishing or credentials.
- Git stores specifications, manifests, schemas, tests and small textual provenance records. Media payloads live outside Git.

## 2. Logical planes

1. Experience plane: web/PWA, desktop/mobile controller, project review and operator console.
2. Project plane: briefs, scripts, storyboards, scenes, shots, timeline/EDL and delivery manifests.
3. Agent plane: specialist profiles and typed tasks, delegated through existing EKTA Agent Ecosystem.
4. Orchestration plane: existing Plugin Orchestration planner, approval policy, job ledger (future), queue and worker broker (future).
5. Model/engine plane: local and remote model adapters, ComfyUI, image/video/audio providers, FFmpeg, Blender and NLE adapters.
6. Asset plane: metadata catalog, local/object storage, hashes, lineage, rights and retention.
7. Evidence plane: prompts, model/version, adapter/version, inputs, outputs, parameters, logs, metrics, review decisions and hashes.
8. Governance plane: capability grants, human approvals, license review, data policy, cost limits and audit events.

## 3. Reference topology

```text
Web / PWA / Desktop / Android Controller
                 |
       Creative Studio API
                 |
      Project & Asset Services
                 |
       Creative Task Planner
                 |
   Existing EKTA Plugin Orchestration
                 |
       Approval / Capability Gate
                 |
          Job Broker (future)
          /              \
 Local Worker             Remote Worker
    |                         |
ComfyUI / FFmpeg /       Provider APIs /
Blender / Local Models   Hosted Models
    \                         /
      Artifact + Evidence Store
                 |
        QA / Human Review
                 |
       Approved Export Package
```

The Job Broker and workers are target components; this branch does not enable them.

## 4. Core domain entities

- CreativeProject: identity, revision, owner, brief, target platforms, budget and policy.
- CreativeTask: typed task, dependencies, requested capability, inputs, resource budget and approval requirement.
- Scene / Shot: narrative order, duration, prompt, references, camera, continuity constraints and expected output.
- ModelDescriptor: provider, model/version, task capabilities, license, execution mode, hardware profile and provenance.
- EngineAdapter: interface/version, platform support, input/output formats, permissions, timeout, cancellation and health.
- MediaAsset: immutable asset ID, media type, storage URI, hash, dimensions/duration, source, rights, lineage and review state.
- RenderJob: deterministic inputs, timeline/EDL, codec/profile, output and execution evidence.
- Approval: actor, scope, revision, decision, timestamp and expiry.
- EvidenceRecord: exact source, revision, parameters, hashes, logs, test and review results.

## 5. Workflow lifecycle

DRAFT → VALIDATED → PLANNED → AWAITING_APPROVAL → QUEUED → RUNNING → REVIEW_REQUIRED → ACCEPTED → EXPORTED

Terminal/error states: REJECTED, FAILED, CANCELLED, BLOCKED. State changes must be revision-bound and audited. A failed or cancelled job must not be reported as completed.

## 6. Adapter boundary

Every adapter declares stable ID/version, owner, license, capabilities, supported platforms/architectures, input/output schemas, execution mode, required permissions, resource profile, timeout, cancellation, health check, error taxonomy and evidence outputs. Model names are not adapter identities. Provider-specific behavior must not leak into project-domain contracts.

## 7. Local/cloud routing

Routing evaluates task compatibility, quality target, data classification, license, hardware availability, latency, cost ceiling and user policy. Local is preferred when quality and resource constraints permit. Cloud use requires an explicit provider grant and per-project cost ceiling. No silent fallback may transmit local assets to a remote provider.

## 8. Persistence and asset strategy

- Project metadata: JSON/YAML with schema validation and revision history.
- Local development: filesystem plus SQLite adapter candidate.
- Shared/production: PostgreSQL and S3-compatible object storage candidates.
- Large media is stored by content hash; metadata stores URI, size, MIME, hash, rights and lineage.
- Never store API keys, cookies or access tokens in project manifests or Git.
- Export bundles include manifest and checksums; binary inclusion is policy-controlled.

## 9. Reliability and observability

Idempotency keys for generation/render requests; bounded retries; explicit cancellation; resumable job states; resource quotas; structured logs; per-job trace IDs; output checksums; provider request IDs; cost/usage records; health probes; dead-letter handling (future broker).

## 10. Failure domains

Model/provider outage, GPU memory exhaustion, unsupported model version, missing weights, invalid prompt/media, storage full, timeout, cancellation, malformed output, rights denial, schema drift and render mismatch. Fail closed for policy, rights and approval errors; do not retry non-idempotent publishing operations.

## 11. Integration contracts

- Agent tasks: `schemas/agent-task.schema.json` and Agent Ecosystem policy.
- Tool manifests/workflows: `schemas/plugin-manifest.schema.json`, `schemas/plugin-workflow.schema.json`.
- Adapter conventions: `docs/EKTA_STUDIO/TOOL_ADAPTERS.md`.
- Media intake: ICI user-authorized local handoff only.
- Workstation/device services: future adapter to JARYAN Workstation; no duplicated device shell.
- Knowledge: CAEA and EKTA taxonomy; no parallel taxonomy.

## 12. Deployment profiles

- Hybrid personal: local controller/storage/worker plus optional cloud providers.
- Local-only: all data and supported inference remain on local hardware; unsupported models marked unavailable.
- Remote production: remote worker only after explicit configuration, security review and budget authorization.
- Mobile controller: project control and review; heavy generation is delegated, not assumed on phone hardware.
