# EKTA AI Avatar Engineering Atlas

**Subsystem ID:** EKTA-AAVE-0001  
**Version:** 0.1.0  
**Status:** RESEARCH BASELINE / DESIGN SPECIFICATION  
**Integration target:** JARYAN Creative Studio + ImageForge + Media & Motion Foundry + Vision Intelligence Agent  
**Execution default:** PLAN_ONLY; local-first; provider-neutral; approval-gated

## Purpose

This atlas reverse-engineers the observable behavior of the ChatGPT AI Avatar plugin and translates its capabilities into reusable EKTA engineering specifications. It also maps open-source image, portrait-animation, speech, lip-sync and workflow engines that can be integrated through existing EKTA adapter contracts.

This is an additive knowledge and architecture package. It does not duplicate the JARYAN Creative Studio runtime, agent system, orchestration planner, ImageForge raster engine, Media & Motion Foundry project store, or Vision Intelligence Agent.

## Findings summary

The referenced AI Avatar plugin exposes three service families:

1. Avatar prompt generation: accepts subject description, style, usage, mood, background, colors and variation count; returns a main prompt, negative prompt, prompt variants, framing/aspect ratio and tips.
2. Talking-avatar video planning: converts a script and delivery assumptions into a timed presentation plan and subtitle-oriented output.
3. Profile image sizing: returns platform-specific upload dimensions and crop guidance.

The plugin is a planning/prompting layer, not a disclosed image/video inference engine. Its outputs are intended for downstream image or video tools. It does not expose a documented model identifier, weights, training corpus, inference endpoint, image-generation implementation, or internal source code. Therefore this atlas describes observable contracts and architecture hypotheses, not proprietary internals.

## Existing EKTA integration points

| Existing subsystem | Reuse boundary |
|---|---|
| JARYAN Creative Studio | Project/task lifecycle, adapter contracts, permissions, approvals, asset metadata and evidence |
| ImageForge | Deterministic raster normalization, effects, resizing and output verification |
| Media & Motion Foundry | Media project, timeline, audio/video processing, FFmpeg and delivery |
| Vision Intelligence Agent | Face/scene inspection, image quality and asset retrieval; not identity inference without consent |
| Plugin Orchestration | Existing capability gate, approval policy, audit and execution routing |
| CAEA | Creative knowledge, style taxonomy, composition and production methods |

## Target capability pipeline

`Brief → PromptPlan → AssetSpecification → EngineRoute → GenerationJob → QA → Review → Export`

The prompt planner must remain engine-independent. Engines are replaceable adapters and must declare supported modalities, input/output schemas, license, model revision, resource profile, privacy behavior and cost.

## Proposed deliverables

- Observable behavior and contract analysis: [REVERSE_ENGINEERING.md](REVERSE_ENGINEERING.md)
- Open-source reference implementations: [REFERENCE_IMPLEMENTATIONS.md](REFERENCE_IMPLEMENTATIONS.md)
- Capability mapping: [CAPABILITY_MATRIX.md](CAPABILITY_MATRIX.md)
- Security, consent and licensing: [SECURITY_AND_RIGHTS.md](SECURITY_AND_RIGHTS.md)
- Implementation sequence and acceptance gates: [ROADMAP.md](ROADMAP.md)

## Status semantics

- **CONFIRMED:** explicitly exposed by the plugin interface or repository evidence.
- **INFERRED:** architectural interpretation from observable inputs/outputs.
- **CANDIDATE:** external project or technology requiring verification.
- **NOT IMPLEMENTED:** no EKTA implementation or runtime evidence is established by this document.
- **NOT RUN:** validation has not been executed.

## Non-goals

- Reconstructing private source code or proprietary model weights.
- Circumventing partner APIs, access controls or licensing.
- Uploading private face images, voice samples or media without explicit authorization.
- Claiming generation, local inference or provider integration before an adapter is implemented and tested.
- Copying entire external repositories into EKTA. Reference projects are registered with canonical URLs, licenses to verify, role and provenance; code reuse requires a separate license and dependency review.
