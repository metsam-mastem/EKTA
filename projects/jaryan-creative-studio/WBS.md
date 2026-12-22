# JARYAN Creative Studio — Work Breakdown Structure

**Revision:** 0.1.0  
**Delivery target:** FULL  
**Execution status:** staged; tasks below are not all implemented

| WBS | Work package | Deliverables | Dependency | Exit evidence |
|---|---|---|---|---|
| 1.0 | Governance and product baseline | Charter, scope, ADR, risk register | EKTA governance | reviewed scope and traceability |
| 1.1 | Domain and identity | IDs, project/media/task models | 1.0 | schema and uniqueness tests |
| 1.2 | Agent/task contracts | specialist profiles and task envelopes | Agent Ecosystem | schema and policy tests |
| 1.3 | Model/engine registry | model and adapter manifests | Plugin Orchestration | registry validation |
| 1.4 | API contracts | project, asset, job, approval, render APIs | 1.1–1.3 | OpenAPI validation |
| 1.5 | Security | capability map, rights, secrets, sandbox, quotas | 1.0–1.4 | threat review and negative tests |
| 2.0 | Project and asset services | project CRUD, asset metadata, lineage | 1.x | integration tests |
| 2.1 | Local storage adapter | filesystem/SQLite metadata | 2.0 | traversal, atomicity and recovery tests |
| 2.2 | Model discovery | static catalog + manual refresh workflow | 1.3 | source/license evidence |
| 2.3 | Local engine discovery | ComfyUI/FFmpeg/Blender health adapters | 1.3 | fake-runner and local smoke tests |
| 3.0 | Image pipeline | prompt, references, generation, variation, QA | 2.x | deterministic fixture tests |
| 3.1 | Video pipeline | shot plan, image/text-to-video, continuity | 3.0 | sample project and quality review |
| 3.2 | Audio pipeline | ASR/TTS/music/SFX/mix | 2.x | synchronization and rights tests |
| 3.3 | Editing pipeline | EDL/timeline, FFmpeg render, editor handoff | 3.0–3.2 | render profile and output probes |
| 3.4 | Content pipeline | scripts, captions, localization, repurposing | 1.2 | language/content QA |
| 4.0 | Agent orchestration | plan, approval, bounded execution, cancellation | 1.2, existing orchestrator | policy and lifecycle tests |
| 4.1 | Worker isolation | process/container/remote worker boundaries | 4.0 | sandbox escape and resource tests |
| 4.2 | Model routing | local/cloud compatibility and budget routing | 2.2, 4.0 | routing matrix tests |
| 5.0 | Studio UI | dashboard, storyboard, labs, timeline, library | 2.x–4.x | browser E2E and accessibility |
| 5.1 | Review and approval | compare, annotate, accept/reject, revision locks | 4.0, 5.0 | approval audit tests |
| 5.2 | Delivery and publishing | deterministic export, platform profiles, publish adapters | 3.3, 5.1 | explicit approval and export tests |
| 6.0 | Benchmark and observability | model benchmark, cost, latency, quality metrics | 2.2–4.2 | reproducible benchmark report |
| 6.1 | Commercial readiness | license matrix, packaging, support, pricing controls | all | legal/license and operational review |

## Sequencing

- Wave A: 1.0–1.5 (foundation and contracts).
- Wave B: 2.0–2.3 (local project/asset and engine discovery).
- Wave C: 3.0–3.4 (media pipelines).
- Wave D: 4.0–4.2 (governed multi-agent and hybrid execution).
- Wave E: 5.0–5.2 (full user experience and delivery).
- Wave F: 6.0–6.1 (benchmark and commercialization).

Independent research and schema drafting may run in parallel. Shared registries, project identity and API contract writes are serialized. Provider execution, installation, account linking, payment and publishing remain approval-gated.

## Critical path

Identity/schema → adapter/model registry → project/asset services → local engine adapter → image/video/audio pipeline → render/QA → agent execution broker → UI review → export/publishing.

## Release gates

- Gate G0: architecture and threat model reviewed.
- Gate G1: schemas and static registries validated.
- Gate G2: local image pipeline passes reproducible tests.
- Gate G3: video/audio/edit pipeline passes fixture and output validation.
- Gate G4: agent execution is sandboxed, approved and auditable.
- Gate G5: hybrid routing and budget limits pass.
- Gate G6: UI, accessibility, recovery and delivery acceptance pass.
- Gate G7: licensing and commercial readiness independently reviewed.
