# EKTA AI Avatar & Digital Human Engineering Atlas

**Subsystem ID:** EKTA-AAVE-0001  
**Atlas ID:** EKTA-ATL-000013  
**Version:** 0.2.0  
**Status:** DOCUMENTED + CPU-ONLY PLANNING PROTOTYPE IMPLEMENTED; MODEL RUNTIMES NOT INTEGRATED  
**Parent:** JARYAN Creative Studio / Media & Motion Foundry  
**Execution default:** PLAN_ONLY; local-first; provider-neutral; approval-gated

## Purpose and system boundary

This atlas analyzes the observable capabilities of the ChatGPT AI Avatar plugin and specifies an extensible EKTA avatar production pipeline. The plugin's private source, model weights, training corpus and inference backend are not exposed. The analysis is therefore black-box: confirmed interface behavior is separated from architectural inference.

The observable service families are:
1. Structured avatar prompt generation (subject, style, usage, mood, background, colors and bounded variations).
2. Talking-avatar video planning (script, timing assumptions and subtitle-oriented output).
3. Profile image size/crop guidance.

These services do not establish that the plugin itself performs image or video inference. EKTA separates planning from downstream generation engines.

## Delivered artifacts

| Area | Canonical path | State |
|---|---|---|
| Functional reverse engineering | [REVERSE_ENGINEERING.md](REVERSE_ENGINEERING.md) | DOCUMENTED |
| Exact connected plugin contracts | [PLUGIN_CONTRACT.md](PLUGIN_CONTRACT.md) | DOCUMENTED |
| External reference implementations | [REFERENCE_IMPLEMENTATIONS.md](REFERENCE_IMPLEMENTATIONS.md) | DOCUMENTED |
| Capability and maturity matrix | [CAPABILITY_MATRIX.md](CAPABILITY_MATRIX.md) | DOCUMENTED |
| Security, identity consent and rights | [SECURITY_AND_RIGHTS.md](SECURITY_AND_RIGHTS.md) | DOCUMENTED |
| Implementation roadmap | [ROADMAP.md](ROADMAP.md) | DOCUMENTED |
| Data and asset lifecycle | [DATA_MODEL.md](DATA_MODEL.md) | DOCUMENTED |
| Engine selection and licensing | [ENGINE_SELECTION.md](ENGINE_SELECTION.md) | DOCUMENTED |
| Integration boundaries | [INTEGRATION_PLAN.md](INTEGRATION_PLAN.md) | DOCUMENTED |
| Commercial use cases | [PRODUCTIZATION.md](PRODUCTIZATION.md) | DOCUMENTED |
| Research sources | [RESEARCH_SOURCES.md](RESEARCH_SOURCES.md) | DOCUMENTED |
| Validation evidence | [VALIDATION_REPORT.md](VALIDATION_REPORT.md) | DOCUMENTED; tests NOT RUN |
| Prompt compiler | [prompt_compiler.py](../../tools/avatar_engineering/prompt_compiler.py) | IMPLEMENTED; local prototype |
| Avatar brief schema | [avatar-brief.schema.json](../../schemas/avatar-brief.schema.json) | ADDED |
| Prompt plan schema | [avatar-prompt-plan.schema.json](../../schemas/avatar-prompt-plan.schema.json) | ADDED |
| Engine profile schema | [avatar-engine-profile.schema.json](../../schemas/avatar-engine-profile.schema.json) | ADDED |
| Generic canvas profiles | [platform-profiles.json](../../data/avatar/platform-profiles.json) | ADDED |
| Unit tests | [test_avatar_prompt_compiler.py](../../tests/test_avatar_prompt_compiler.py) | AUTHORED; NOT RUN |

## Existing EKTA integration points

| Subsystem | Authority |
|---|---|
| JARYAN Creative Studio | Project/task lifecycle, adapter contracts, permissions and approvals |
| ImageForge | Deterministic raster normalization, effects, resizing and output verification |
| Media & Motion Foundry | Media project, timeline, audio/video processing and delivery |
| Vision Intelligence Agent | Visual understanding, retrieval and QA observations |
| Plugin Orchestration | Capability gates, policy, approvals and audit |
| CAEA | Creative knowledge, style taxonomy, composition and production methods |
| SOURCE registry + RAKE | Canonical external source records and controlled acquisition |

Do not create a second project store, agent runtime, workflow planner, media registry or source catalog.

## CPU-only prototype

From the repository root:

```bash
python tools/avatar_engineering/validate.py
python -m unittest tests.test_avatar_prompt_compiler tests.test_avatar_registry -v
python tools/avatar_engineering/prompt_compiler.py --help
python tools/avatar_engineering/prompt_compiler.py profile --id square-master
```

The prototype provides:
- typed input validation;
- deterministic prompt and negative-prompt composition;
- 1–6 controlled composition variants;
- generic canvas profile lookup;
- estimated subtitle cues in SRT and WebVTT.

It does **not** generate images, clone voices, animate faces, execute models, upload media or call providers. Subtitle timing is estimated from word count and must be aligned to measured audio before export.

## Source catalog

Ten digital-human and portrait-animation repositories are registered in the canonical `SOURCE/registry/catalog.json`. Existing ComfyUI, Diffusers, FFmpeg, whisper.cpp, Piper and other resources are reused rather than duplicated. All new records begin as `DISCOVERED` / `METADATA_ONLY`; repository, model, data and third-party rights are separate review items.

See [SOURCE registry](../../SOURCE/registry/RESOURCE_REGISTRY.md) and [research sources](RESEARCH_SOURCES.md).

## Key licensing constraints

- SadTalker: repository README reports Apache-2.0; inspect the exact LICENSE, model files and third-party components.
- LivePortrait: repository code is MIT, but upstream license notes non-commercial research restrictions for bundled InsightFace detection models; replace or separately clear them before commercial use.
- MuseTalk: MIT code does not automatically clear every bundled checkpoint, third-party model or dataset.
- Wav2Lip: treat as non-commercial/research-only unless separate written rights explicitly permit the intended use.
- LiveTalking and OpenAvatarChat: repository license does not automatically clear all selected model backends, voices, submodules or hosted services.

No legal clearance is asserted by this atlas.

## Execution and approval boundaries

- Prompt planning and generic canvas calculations are CPU-only and local.
- Model downloads and external repository acquisition require version pinning, checksum verification, license review and security review.
- Local inference requires an approved adapter, resource limits and a tested worker.
- Remote processing requires explicit per-job approval, provider/region/retention disclosure and cost ceiling.
- Real-person face animation and voice cloning require documented consent and rights.
- Publication always requires human approval.

## Status vocabulary

`CONFIRMED`, `INFERRED`, `CANDIDATE`, `IMPLEMENTED`, `VALIDATED`, `NOT_RUN`, `BLOCKED`, and `DEPRECATED` are distinct. A repository reference is not an integrated adapter; an authored test is not a passed test.
