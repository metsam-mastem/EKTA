# JARYAN Creative Studio

**Subsystem ID:** EKTA-JARYAN-CS  
**Version:** 0.3.0  
**Status:** IMPLEMENTED — architecture, registries, read-only model validation, revision-locked project metadata service and loopback-only project CRUD API. Media pipeline and model execution are not implemented.  
**Delivery target:** Full hybrid creative production environment  
**Canonical repository:** https://github.com/metsam-mastem/EKTA

JARYAN Creative Studio is EKTA's governed, multi-agent media-production subsystem for image, video, audio, editing, post-production and content operations. It coordinates replaceable local and cloud engines through explicit adapters. It is not a parallel agent runtime, workflow engine, model host, media editor or workstation.

## Configuration baseline

- Runtime topology: HYBRID (local-first control and storage; optional remote workers/providers).
- Delivery scope: FULL, staged behind acceptance gates.
- Repository: EKTA; no separate repository.
- Local execution: ComfyUI/model adapters, FFmpeg and Blender are candidates, not assumed installed.
- Cloud execution: optional, provider-specific, policy-gated and cost-capped.
- Default autonomy: PLAN_ONLY.
- Default capabilities: DISCOVER, INSPECT, VIEW. Generation, EDIT, BUILD and PUBLISH require explicit grants; PUBLISH always requires human approval.
- Canonical metadata and source records: Git-native EKTA files; large media bytes remain in user-selected local/object storage, not Git.
- No install, purchase, payment, account connection, credential creation, deployment or publication is authorized by this specification.

## Documentation

- [Product specification](PRODUCT_SPEC.md)
- [Architecture](ARCHITECTURE.md)
- [Work breakdown structure](WBS.md)
- [API and adapter contracts](API_CONTRACTS.md)
- [Implemented project metadata API contract](contracts/project-metadata.openapi.yaml)
- [Security model](SECURITY_MODEL.md)
- [Acceptance tests](ACCEPTANCE_TESTS.md)
- [Project metadata store](PROJECT_STORE.md)
- [Project manifest](project.json)
- [Model registry](registries/models.json)
- [Agent catalog](registries/agents.json)
- [OpenAPI planning baseline](contracts/openapi.yaml)
- [Creative task schema](../../schemas/creative-studio-task.schema.json)
- [Engine adapter schema](../../schemas/creative-studio-adapter.schema.json)
- [Project schema](../../schemas/creative-studio-project.schema.json)
- [Model schema](../../schemas/creative-studio-model.schema.json)
- [Media asset schema](../../schemas/creative-studio-media-asset.schema.json)

## Implemented runtime boundary

The current runtime includes:
- Read-only model-registry validation.
- SQLite-backed local project metadata persistence with JSON Schema validation and transactional optimistic revision checks.
- FastAPI project create/read/update routes under `/api/v1/creative-studio/projects`.
- Loopback-client enforcement and browser Origin / Fetch Metadata checks for project API requests.
- HTTP conflict, missing-record and validation error mapping.

The project API does not import media, schedule jobs, invoke models, access remote providers or publish artifacts. Media ingestion, content-addressed asset storage, task orchestration integration, workers, editing, rendering, UI and publishing remain NOT ENABLED until separately implemented and verified.

## Integration boundaries

- Agent profiles extend `docs/AGENT_ECOSYSTEM/README.md`; no second agent runtime.
- Engine descriptors follow `docs/EKTA_STUDIO/TOOL_ADAPTERS.md` and `schemas/plugin-manifest.schema.json`.
- Workflow planning reuses `runtime/ekta_runtime/plugin_orchestrator.py`; no second DAG planner.
- Instagram intake may supply user-authorized source assets through ICI; ICI remains independently governed.
- JARYAN Workstation may provide the device/workspace shell through a future versioned adapter. This subsystem does not duplicate its OS, filesystem, terminal or workstation services.
- CAEA supplies cross-links for creative disciplines; it is not the media asset store.

## Status semantics

The project metadata service and its loopback-only HTTP routes are implemented. Repository CI evidence must be inspected for the exact commit before marking the new acceptance cases PASS. Model execution, media editing, GPU scheduling, human review UI, publishing and physical-device validation remain NOT_RUN or NOT_ENABLED.
