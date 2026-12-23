# AI Avatar Engineering Implementation Roadmap

**Program:** EKTA-AAVE-0001  
**Parent execution system:** JARYAN Creative Studio  
**Approach:** incremental, testable, local-first

## Phase 0 — Baseline and integration boundary

- [x] Inspect repository governance and existing Creative Studio, ImageForge, Media Foundry and SOURCE registry authorities.
- [x] Record exact observable AI Avatar tool contracts and one synthetic prompt-generation invocation.
- [x] Register ten unique portrait-animation/digital-human source repositories.
- [x] Register EKTA-ATL-000013 and regenerate the derived resource snapshot.
- [x] Define additive schemas and consent/licensing boundaries.

Exit: documentation and metadata are deposited on the feature branch. Runtime CI remains pending.

## Phase 1 — CPU-only planning MVP

- [x] Typed avatar brief validation.
- [x] Deterministic main prompt, negative prompt and 1–6 variations.
- [x] Generic canvas profile resolver.
- [x] Estimated SRT and WebVTT subtitle planner.
- [x] Unit tests authored.
- [ ] Execute unit tests and JSON Schema validation in CI.
- [ ] Verify Persian/English mixed-script prompt rendering and RTL/LTR QA.

Exit: tests pass in CI and output schemas are validated. Until then, tests remain NOT_RUN.

## Phase 2 — Still-image engine adapters

- [ ] Define adapter health, capabilities, input/output, timeout and cancellation contracts.
- [ ] Prototype ComfyUI API integration and/or Diffusers worker.
- [ ] Pin model revision and verify model license, checksum and dependency SBOM.
- [ ] Benchmark quality, latency, memory and disk usage.
- [ ] Add offline and network-egress tests.

Acceptance: no model inference without approved engine profile, model manifest and resource budget.

## Phase 3 — Portrait and talking-avatar pipeline

- [ ] Compare LivePortrait and SadTalker on a fixed, consented/fictional benchmark.
- [ ] Add TTS adapter with voice-rights declaration.
- [ ] Align subtitle cues against measured audio.
- [ ] Evaluate MuseTalk for lip-sync and VideoReTalking for existing-video editing.
- [ ] Compose final media through Media & Motion Foundry / FFmpeg.

Acceptance: A/V duration consistency, subtitle cue bounds, consent gate, provenance, cancellation and reproducible output metadata.

## Phase 4 — Interactive digital human

- [ ] Evaluate OpenAvatarChat and LiveTalking as session/streaming runtimes.
- [ ] Verify all selected submodules, model weights, voice assets and remote services.
- [ ] Add streaming transport, latency monitoring, interruption and escalation.
- [ ] Add privacy and retention controls.

Acceptance: measured end-to-end latency, bounded sessions, explicit remote processing approval and safe fallback.

## Phase 5 — Commercial packaging

- [ ] Implement customer/project intake and rights evidence.
- [ ] Add reusable creator, educator, product-demo and support-avatar templates.
- [ ] Add export profiles with dated official platform sources.
- [ ] Measure inference cost, operator time, revision rate and gross margin.
- [ ] Complete commercial license review and synthetic-media disclosure workflow.

## Phase 6 — Release readiness

- [ ] Complete TEIR: TEST → EVALUATE → IDENTIFY DEVIATION → CORRECT → RETEST → RE-EVALUATE.
- [ ] Attach CI evidence, SBOM/license report, model manifest and artifact checksums.
- [ ] Human approval before merge, deployment or publication.
- [ ] Keep all unexecuted tests NOT_RUN and unresolved rights BLOCKED.

## First practical MVP

The first usable release is the CPU-only planner. It offers immediate value for profile and creator workflows without model downloads, GPU allocation or provider fees. GPU-backed inference is a separate, optional expansion.
