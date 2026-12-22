# ELPE — EKTA Local Processing Engine

ELPE is the resource-adaptive, local-first processing core for Meysam Identity Vault.

## Non-negotiable product contract

- The vault remains useful with no model, no network, no GPU/NPU, and limited memory.
- Deterministic operations run before any model call.
- AI is an optional capability adapter, never a hard dependency for basic product use.
- Private data stays local unless a user explicitly selects an online provider and approves the data scope.
- Unknown device capability is treated conservatively.
- Every workflow emits observable stage events; progress reflects completed stages, not guessed model token counts.
- Core modules are framework-independent ES modules. UI is a separate consumer.
- External side effects require explicit adapters and authorization.

## Current implementation

- core/task-router.js: capability-based routing between deterministic, local-model, remote-model and human-review lanes.
- core/device-policy.js: conservative resource tiers and opt-in model gating; unknown hardware is treated as constrained.
- adapters/indexeddb-journal.js: native IndexedDB job/event/artifact journal.
- adapters/runtime-capabilities.js: local, privacy-preserving device capability hints.
- core/workflow-engine.js: sequential workflow runner with validation, progress events, cancellation and structured results.
- ui/: offline-capable demonstration console using the deterministic core.
- tests/check.mjs: syntax, structure, routing, workflow and cancellation smoke checks.

Workflow metadata and progress events persist in IndexedDB. Running jobs with no progress update for 24 hours are marked INTERRUPTED on next launch; this stale threshold reduces the risk of misclassifying another active tab. Raw task input/output are not journaled by default. This is not a distributed queue or encrypted database; multi-device synchronization, encrypted storage, model adapters and server workers are not yet implemented.

## Architecture boundaries

```
engine/
  core/          pure task policy, device budgets, capability policy and orchestration
  contracts/     versioned task, event and artifact schemas
  adapters/      IndexedDB, filesystem, local model and remote model adapters
  workers/       bounded background execution
  services/      profile, evidence, search and export use-cases
  ui/            independent operator interface
```

Domain logic must not import browser UI, provider SDKs, secrets, or platform-specific code. Adapters implement ports defined by the core. Each adapter has explicit capability reporting, cancellation behavior, error mapping and tests.

## Execution lanes

1. **Deterministic:** normalization, validation, deduplication, indexing, search, hashing, templates and export.
2. **Local model:** optional semantic extraction, classification, summarization, embeddings and creative drafting.
3. **Remote model:** off by default; requires task-specific consent and data-scope preview.
4. **Human review:** identity verification, publishing, permissions, deletion and consequential claims.

A sensitive task must never silently fall back to a remote provider. If local inference is unavailable, the workflow pauses for review or uses a clearly labeled deterministic fallback.

## Device strategy

See [Device Baseline](../docs/DEVICE-BASELINE.md). The reference mobile baseline is Redmi Note 13 5G with a conservative 6 GB physical-RAM assumption. The app must not load a language model at startup or require WebGPU. No LLM is enabled by default on the reference phone. Model support is declared only after on-device measurement.

## UI / local demo

Open ui/index.html in a modern browser. The demo uses no server, API key, external font, CDN or model download. It demonstrates deterministic local processing and live progress. Browser security restrictions may require serving the folder from localhost rather than opening file:// directly.

## Delivery sequence

1. Versioned contracts and schema validation.
2. Deterministic profile/evidence pipeline and safe export.
3. IndexedDB journal, idempotency and process-restart recovery.
4. Device capability and resource-budget adapter.
5. Optional local inference adapter, selected by measured device support.
6. Remote provider gateway behind consent, privacy policy and server-side secrets.
7. Signed plugin manifests, permissions and sandboxing.
8. Android and desktop worker adapters.

## References

- Ollama API, structured outputs and tool calls: https://github.com/ollama/ollama/blob/main/docs/api.md
- Transformers.js browser inference: https://huggingface.co/docs/transformers.js/index
- WebGPU execution: https://huggingface.co/docs/transformers.js/en/guides/webgpu
- ONNX Runtime mobile optimization: https://onnxruntime.ai/docs/tutorials/mobile/
- LiteRT on-device execution: https://developers.google.cn/edge/litert/overview
- LiteRT-LM: https://developers.google.com/edge/litert-lm/overview
- Temporal durable execution concepts: https://docs.temporal.io/durable-execution
