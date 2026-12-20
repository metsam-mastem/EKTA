# UWIA — Memory, Development and Creative Production Integration

**Document ID:** EKTA-UWIA-INT-0001  
**Version:** 0.1.0  
**Status:** INTEGRATION CONTRACT  
**Date:** 2026-12-20

## 1. Objective

Connect the Universal Workbench to EKTA's existing memory, software development and creative-production capabilities through stable references and adapters. This document extends UWIA; it does not introduce another workbench runtime, memory store, project registry, plugin registry, worker scheduler or media engine.

## 2. Canonical subsystem ownership

| Capability | Canonical EKTA owner | Workbench integration |
|---|---|---|
| Session/project/episodic memory envelopes | Universal Canonical Memory (UCM) | Context retrieval and source-linked writes |
| Taxonomy and concept identity | EKTA taxonomy and encyclopedia | Read-only context and typed references |
| Knowledge relations | Existing graph runtime | Related-project and dependency context |
| Full-text retrieval | Existing search runtime / UCM FTS5 | Scoped retrieval adapter |
| Knowledge intelligence and evidence-linked discovery | Knowledge Intelligence | Typed retrieval and provenance-aware context assembly |
| Model/provider routing | AI Platform Runtime / Model Gateway (PR #343) | AI-assisted editor and production requests |
| Agent identity and lifecycle | Agent Ecosystem | Delegated, policy-bound tasks |
| Tools, plugins and workflow DAG | Plugin Orchestration | Tool resolution and execution planning |
| Human workspace and IDE shell | EKTA Studio + UWIA | Project shell, editor/terminal panels and previews |
| Creative project and media assets | Media & Motion Foundry | Creative workspace profile and artifact handoff |
| Creative project metadata / agent composition | JARYAN Creative Studio | Project-level integration |
| Deterministic image processing | ImageForge | Existing adapter/engine; do not duplicate |
| Visual interpretation and retrieval | Vision Intelligence Agent | Optional analysis adapter |
| Local staging and file operations | Existing Workspace / File Draft services | Safe staging and controlled promotion |

## 3. Memory integration contract

UCM remains the canonical memory envelope and provenance owner. Workbench state is not automatically canonical memory.

### 3.1 Context retrieval request

Minimum fields:
- `workspace_id`, `project_ref`, `task_ref`;
- exact repository revision and relevant file/artifact digests;
- requested memory classes and domain filters;
- retrieval purpose and maximum result/token budget;
- allowed source scopes and sensitivity ceiling.

### 3.2 Context retrieval result

Each result must retain:
- UCM memory/source identifiers;
- source URI or repository path;
- source revision and digest;
- source anchors where available;
- memory class, domain and temporal metadata;
- retrieval method and score;
- uncertainty/conflict flags.

No source-free summary may be presented as verified project fact. Context assembly must exclude unrelated projects and enforce sensitivity and authorization boundaries.

### 3.3 Memory write lifecycle

`CAPTURE → PRESERVE_RAW → EXTRACT → NORMALIZE → VALIDATE → LINK → REVIEW → COMMIT_TO_UCM`

- Raw source remains retrievable.
- Derived records link to source and transformation.
- Model-generated extraction is marked as a proposal until validated.
- Project decisions are linked to existing decision/evidence records.
- Deletion, retention and export follow UCM governance; caches are not canonical records.

## 4. Development workspace profile

The code profile composes:
- repository/workspace manager;
- IDE Adapter (candidate: Eclipse Theia or Monaco-based shell);
- language servers (LSP) and debug adapters (DAP);
- terminal adapter;
- Git operations and diff/review panel;
- build/test workers;
- AI Model Gateway and policy-bound tool broker;
- artifact/evidence registration.

The editor is an adapter, not the owner of repository identity or execution policy. The first implementation should use existing EKTA workspace and API services; no independent IDE fork is required.

## 5. Creative production workspace profile

The creative profile composes the existing Media & Motion Foundry and JARYAN Creative Studio. Initial executable scope is the existing local media project/intake/validation/FFmpeg rough-cut pipeline.

| Modality | Existing/candidate engine | Current integration maturity |
|---|---|---|
| Video/transcode | FFmpeg | Bounded local renderer exists; audio/multitrack features remain out of scope |
| 3D/modeling/animation | Blender | Candidate adapter; installation/integration not claimed |
| CAD | FreeCAD / OpenSCAD | Candidate adapter; format-specific tests required |
| Raster/vector | Krita / GIMP / Inkscape | Candidate adapters; installation/integration not claimed |
| Video editing | Kdenlive / Shotcut | Native project handoff to be evaluated |
| 2D animation | OpenToonz / Synfig | Candidate adapters |
| Audio | Ardour / Audacity / LMMS | Candidate adapters |
| Interactive | Godot | Candidate adapter |
| Timeline interchange | OpenTimelineIO | Interchange adapter; loss reporting required |
| AI workflows | ComfyUI / local inference | Candidate adapter; model license and hardware gates apply |

A candidate tool is not an implemented adapter. Every integration requires a pinned version, license evidence, platform matrix, executable identity, permission declaration, resource envelope, health check, cancellation behavior and conformance tests.

## 6. Shared artifact and run lineage

A successful worker run must bind:
- run and workspace identifiers;
- input artifact IDs and SHA-256 digests;
- worker/adapter ID and exact version;
- operation ID and validated parameters;
- policy decision and approval reference;
- environment/platform and resource limits;
- output artifact IDs and SHA-256 digests;
- logs, test/QC evidence and terminal status.

Use the existing Media Foundry content-addressed asset intake and evidence report where applicable. Do not create a second asset catalog until a demonstrated contract gap exists. A cross-domain Artifact Registry may be introduced only as a thin facade over existing asset owners, with an explicit ADR and migration-free compatibility proof.

## 7. Runtime profiles

- **Android controller:** project/context navigation, capture, lightweight edits, queue/run monitoring and worker dispatch. Heavy rendering is delegated.
- **Local desktop:** editor, terminal, build/test, CAD, audio/video and 3D workers where installed.
- **Browser/PWA:** workspace shell, lightweight editing, previews and local API calls; browser sandbox limitations remain explicit.
- **Offline portable:** local metadata, UCM, cached dependencies and only those workers whose binaries/models have been lawfully acquired.
- **Hybrid:** local-first execution; remote models/workers require explicit egress and data-transfer authorization.

## 8. Security and policy

Tool metadata is not a permission grant. All writes and execution go through existing policy/capability owners. Deny network by default. Never store provider credentials in Git, project manifests, logs or memory content. Treat source projects, plugins, media, model files and generated HTML as untrusted. Isolate active previews. Keep private media and model weights outside public Git.

## 9. Delivery gates

1. Reconcile this map against UCM PR #342 and Model Gateway PR #343.
2. Validate current UWB schema tests and existing Media Foundry tests.
3. Add a read-only context adapter to existing UCM/search contracts.
4. Add a single end-to-end job using the existing Media Foundry renderer and artifact/evidence outputs.
5. Add a single code-workspace smoke path using existing editor/terminal handoff.
6. Only then add new workers one modality at a time.

## 10. Explicit non-claims

This integration contract does not claim that Theia is installed, that all candidate creative tools are installed, that all file formats are supported, that UCM v0.2 is merged, or that PR #343 is merged. Browser/desktop/Android end-to-end validation remains separate until executed.
