# JARYAN Creative Studio — Product Specification

**Revision:** 0.1.0  
**Status:** PROPOSED product baseline

## 1. Product objective

Provide one project-centric production environment that turns a brief into a reviewable, traceable media package: brief → script → storyboard → source assets → image/video/audio generation → edit decision list → rendered outputs → QA → approved delivery.

## 2. User roles

- Producer: owns brief, budget, schedule and final acceptance.
- Creative director: owns concept, style and narrative direction.
- Operator: configures engines, storage and resource budgets.
- Reviewer: evaluates generated assets and edits.
- Publisher: performs explicitly approved distribution.
- Agent: performs only assigned, capability-bounded tasks.

## 3. Workspaces

1. Project Dashboard — jobs, approvals, budget, milestones and status.
2. Brief & Script — requirements, audience, platform, claims and script revisions.
3. Storyboard — scenes, shots, references, camera, continuity and duration.
4. Image Lab — text/image conditioning, variations, inpainting and upscaling.
5. Video Lab — text/image/video conditioning, shot generation and extensions.
6. Audio Lab — speech, music, sound effects, cleanup and synchronization.
7. Editing Studio — timeline, EDL, cuts, transitions, titles, captions and color.
8. Asset Library — metadata, hashes, rights, lineage, versions and storage references.
9. Agent Control — plans, task graphs, approvals, run evidence and cancellation.
10. Model & Engine Registry — capabilities, versions, license, resource profile and health.
11. QA & Delivery — technical checks, human review, exports and delivery manifests.

## 4. Full capability scope

- Image generation, variation, inpainting, outpainting, background removal and upscale.
- Video generation from text, image and supported reference media; shot extension and multi-shot assembly.
- Character/style/scene continuity using explicit reference packs and review gates.
- Script, storyboard, shot list, captions, localization and metadata generation.
- Speech synthesis, transcription, sound effects, music and audio cleanup.
- Non-destructive editing through project/timeline/EDL representations and external editor adapters.
- FFmpeg-based deterministic render and transcode jobs.
- Blender scene/render handoff where required.
- Content repurposing for platform-specific aspect ratios and durations.
- Asset provenance, source rights, model/license records, cost and resource accounting.
- Multi-model benchmark harness with fixed prompt/reference/test sets.
- Hybrid local/cloud routing with explicit data-classification and cost policy.

## 5. Non-goals

- Reimplementing ComfyUI, Blender, FFmpeg, Kdenlive or a commercial NLE.
- Training foundation models in the first delivery.
- Unrestricted agent shell access or arbitrary model/plugin code loading.
- Automatic social posting or publishing without human approval.
- Circumventing provider access controls, watermarks, licensing or platform restrictions.
- Committing large binary media or model weights to Git.

## 6. Quality attributes

Reproducibility, traceability, recoverability, portability, modularity, low-cost routing, accessibility, Persian/English support, RTL/LTR support, offline-capable project metadata and graceful degradation when cloud providers are unavailable.

## 7. Delivery tiers

- D0 Foundation: manifests, schemas, registry, architecture, read-only validation.
- D1 Local production: local engine discovery, ComfyUI adapter, image generation and FFmpeg render pipeline.
- D2 Video/audio: video model adapters, audio pipeline, shot continuity and EDL.
- D3 Agent orchestration: plan/approve/execute/verify with bounded workers and audit trail.
- D4 Hybrid operations: optional cloud providers, routing, cost controls and failover.
- D5 Full studio: review UI, project collaboration, publishing adapters, benchmark and commercial packaging.

A tier is complete only when its acceptance tests pass. The full scope is a target, not a claim that every tier is currently implemented.
