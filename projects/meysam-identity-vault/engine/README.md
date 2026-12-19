# ELPE — EKTA Local Processing Engine

ELPE is the local-first deterministic processing core for Meysam Identity Vault.

## Design rules
- Deterministic operations run before any model call.
- AI is an optional capability adapter, never a hard dependency for basic product use.
- Private data stays local unless a user explicitly selects an online provider and approves the data scope.
- Every workflow emits observable stage events; progress reflects completed stages, not guessed model token counts.
- Core modules are framework-independent ES modules. UI is a separate consumer.
- External side effects require explicit adapters and authorization.

## Current scaffold
- `core/task-router.js`: capability-based routing between deterministic, local-model and remote-model lanes.
- `core/workflow-engine.js`: sequential workflow runner with progress events, cancellation and structured results.
- `ui/`: offline-capable demonstration console using the deterministic core.

This is an initial executable scaffold, not yet a production durable queue. Browser reload recovery, multi-device synchronization, secure persistence, model adapters and server workers are later milestones.

## Clean architecture boundaries
```
engine/
  core/       pure task classification and workflow orchestration
  adapters/   local/remote model, file, media and storage adapters (future)
  contracts/  versioned task and event schemas (future)
  workers/    background execution workers (future)
  ui/         independent operator interface
```

## Run
Open `ui/index.html` in a modern browser. The demo uses no server, API key, external font, CDN or model download. It demonstrates deterministic local processing and live progress. Browser security restrictions may require serving the folder from localhost rather than opening file:// directly.

## Roadmap
1. Add schema validation and a deterministic resume/profile pipeline.
2. Add durable IndexedDB job journal and crash recovery.
3. Add Ollama adapter with health check, structured output and cancellation.
4. Add browser inference adapter through Transformers.js/ONNX where device capability allows.
5. Add remote provider gateway behind consent, privacy policy and server-side secrets.
6. Add signed plugin manifests, permissions and sandboxing.
7. Add Android/desktop worker adapters.

## References
- Ollama API, structured outputs and tool calls: https://github.com/ollama/ollama/blob/main/docs/api.md
- Transformers.js browser inference: https://huggingface.co/docs/transformers.js/index
- WebGPU execution: https://huggingface.co/docs/transformers.js/en/guides/webgpu
- Temporal durable execution concepts: https://docs.temporal.io/durable-execution
