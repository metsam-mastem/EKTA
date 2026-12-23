# Integration Plan

## Boundary map

- Prompt planning: `tools/avatar_engineering/prompt_compiler.py` (CPU-only).
- Task lifecycle and approvals: JARYAN Creative Studio + Plugin Orchestration.
- Still image normalization: ImageForge.
- Portrait and talking-head inference: replaceable external adapters; not implemented by this package.
- Timeline and final media: Media & Motion Foundry.
- Visual QA and retrieval: Vision Intelligence Agent.
- Creative methods and style taxonomy: CAEA.

## Adapter contract

Every adapter must expose:
- immutable adapter ID and version;
- repository URL and pinned revision;
- repository/code license, model license, dataset and third-party license states;
- accepted input/output media types and schemas;
- capabilities and execution mode;
- health check, timeout, cancellation and bounded resource profile;
- offline/network behavior and data sent to remote providers;
- deterministic settings/seed support where available;
- output checksums and provenance metadata;
- failure codes and retry safety.

## Job state machine

`DRAFT → VALIDATED → AWAITING_APPROVAL → QUEUED → RUNNING → OUTPUT_REVIEW → ACCEPTED | REJECTED | FAILED | CANCELLED`

No transition to RUNNING may occur if the rights/consent gate is unresolved, model terms are unverified for the requested use, resources exceed the declared budget, or the execution route is not approved.

## Deployment profiles

### Profile A — Android controller

Termux/mobile handles brief entry, prompt compilation, job review, metadata, approvals and local file handoff. Heavy generation is not assumed to run on the handset.

### Profile B — Local GPU worker

Linux/Windows workstation hosts model runtimes in isolated environments. Keep model cache outside Git; pin dependencies; restrict network egress; monitor VRAM, disk, temperature and runtime.

### Profile C — Remote worker

Only use after explicit per-job approval. Show provider, data transmitted, region/retention policy, cost ceiling and cancellation behavior before upload.

## Rollout

1. Merge-ready CPU-only planning prototype after CI and schema validation.
2. One image adapter proof-of-concept, isolated from production.
3. One portrait animation backend with fixed benchmark set.
4. Lip-sync stage and measured audio alignment.
5. Real-time avatar only after latency and security review.
6. Commercial service packaging only after license and rights audit.
