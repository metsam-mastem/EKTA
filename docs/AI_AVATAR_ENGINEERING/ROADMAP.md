# AI Avatar Engineering Implementation Roadmap

**Program:** EKTA-AAVE-0001  
**Parent execution system:** JARYAN Creative Studio  
**Approach:** incremental, testable, local-first

## Phase 0 — Baseline and contract alignment

- [ ] Review existing JARYAN task, adapter and media-asset schemas.
- [ ] Confirm ImageForge and Media & Motion Foundry integration boundaries.
- [ ] Add source register entries and immutable revisions for selected upstream projects.
- [ ] Define platform profile data schema and update policy.
- [ ] Define consent and rights fields without duplicating existing governance schemas.

Exit criteria: no duplicate runtime or schema; traceable source register; reviewed boundaries.

## Phase 1 — Prompt and profile compiler (CPU-only MVP)

- [ ] Implement typed avatar brief schema.
- [ ] Implement style/use/mood/background normalization.
- [ ] Generate main prompt, negative prompt and bounded variants.
- [ ] Implement platform crop profiles and safe-area calculations.
- [ ] Produce JSON evidence with source brief hash and compiler version.
- [ ] Add Persian/English prompt templates and RTL/LTR QA.

Acceptance tests:
- invalid enum and out-of-range variations are rejected.
- deterministic input produces stable structured output.
- platform profile version and checked date are present.
- original source images are never overwritten.
- generated prompt output contains no claim of model execution.

## Phase 2 — Still-image engine adapters

- [ ] Define adapter health, capabilities, input/output and cancellation contracts.
- [ ] Prototype ComfyUI API integration and/or Diffusers worker.
- [ ] Add model/license manifest and weight checksum verification.
- [ ] Benchmark quality, latency, memory and disk usage.
- [ ] Add cost and cloud-egress approval gates.

Acceptance tests: offline mode, denied-network behavior, reproducible metadata, quota enforcement and output validation.

## Phase 3 — Talking-avatar pipeline

- [ ] Add TTS adapter with voice-rights declaration.
- [ ] Add script segmentation and subtitle timing.
- [ ] Integrate one portrait animation backend (LivePortrait or SadTalker).
- [ ] Integrate one lip-sync backend (MuseTalk) only after resource/license review.
- [ ] Compose final media through Media & Motion Foundry / FFmpeg.
- [ ] Compare estimated caption timing with actual audio duration.

Acceptance tests: A/V duration consistency, subtitle cue bounds, cancellation, identity/consent gate and no silent remote fallback.

## Phase 4 — Interactive avatar and productization

- [ ] Evaluate LiveTalking and OpenAvatarChat for real-time sessions.
- [ ] Add streaming transport, latency monitoring and session lifecycle.
- [ ] Add reusable templates for creator, educator, product demo and customer support.
- [ ] Add export profiles for social platforms.
- [ ] Add usage metering and cost caps.
- [ ] Conduct security, accessibility and commercial-license review.

## Phase 5 — Release readiness

- [ ] Complete TEIR: TEST → EVALUATE → IDENTIFY DEVIATION → CORRECT → RETEST → RE-EVALUATE.
- [ ] Publish only after explicit approval.
- [ ] Attach test evidence, model manifest, SBOM/license report and artifact checksums.
- [ ] Keep all unexecuted tests marked NOT RUN; blocked integrations marked BLOCKED.

## First practical MVP recommendation

Build the CPU-only prompt compiler, profile-size resolver and subtitle planner first. These features are inexpensive, useful immediately and do not require model weights or GPU infrastructure. Then add one local image workflow and one talking-head backend after hardware benchmarks.
