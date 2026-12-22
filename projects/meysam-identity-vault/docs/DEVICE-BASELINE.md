# Device Baseline and Adaptive Execution Policy

**Status:** Engineering baseline, not a measured benchmark report.  
**Reference device:** Xiaomi Redmi Note 13 5G (Dimensity 6080, Mali-G57 MC2, LPDDR4X; retail memory configurations vary).

## Product rule

The product must remain useful when no neural model is installed, no network is available, and the device has limited RAM, storage, battery, or CPU capacity. A model is an optional accelerator for selected tasks, never a prerequisite for opening the vault, reading the portfolio, editing drafts, validating records, searching locally, or exporting data.

## Conservative device tiers

| Tier | Working assumption | Required behavior |
|---|---|---|
| Tier 0 — constrained | 2–3 GB RAM, low-end CPU | Static portfolio, plain-text records, basic search, schema validation, small exports; no local LLM |
| Tier 1 — baseline mobile | 4–6 GB RAM, mid-range CPU | Full deterministic ELPE pipeline, IndexedDB journal, offline PWA, bounded file processing; AI remains optional |
| Tier 2 — capable mobile | 8 GB RAM class | Tier 1 plus optional compact on-device models after runtime capability and thermal checks |
| Tier 3 — workstation | 16 GB+ RAM | Local model server, batch indexing, media processing, local agent workers |
| Tier 4 — accelerated workstation | 32 GB+ RAM and suitable GPU | Larger local models and parallel media/agent workloads, subject to measured VRAM/RAM |

These are product engineering tiers, not claims that every device in a tier achieves a particular tokens-per-second rate.

## Redmi Note 13 5G baseline

- Treat 6 GB physical RAM as the safe design target even if the user's retail variant has more.
- Do not count Android memory expansion / swap as physical RAM.
- Do not require GPU, NPU, WebGPU, or a persistent background process.
- Avoid loading a language model during app startup.
- Use small bounded batches, streaming file reads where available, and cancellation checkpoints.
- Keep the app shell and core records available offline.
- Do not run CPU-heavy tasks continuously in the background; pause on battery saver, low battery, thermal pressure, or app backgrounding.
- Use responsive layouts and touch targets; the primary workflow must work at phone width.

## Adaptive capability detection

At startup, collect only local runtime capabilities needed for scheduling:
- navigator.deviceMemory when available (coarse browser hint only).
- navigator.hardwareConcurrency when available (hint only).
- available storage estimate through navigator.storage.estimate() when supported.
- online/offline state, visibility, reduced-motion preference.
- native runtime capabilities only when a signed Android adapter explicitly reports them.

Do not fingerprint the device or send capability data to a server by default. Missing capability signals mean "unknown", not "high capability".

## Execution policy

1. **Deterministic local:** normalization, schema validation, sorting, hashing, metrics, templates, search, export, policy checks.
2. **Compact local model:** optional semantic extraction, classification, summarization, embeddings, only when model is explicitly installed and a memory/thermal budget passes.
3. **Remote model:** disabled by default; requires per-task consent, data-scope preview, provider configuration, and a visible network indicator.
4. **Human review:** identity verification, public claims, publishing, permissions, deletion, and other consequential actions.

Sensitive records never fall back to remote inference silently. A missing local model causes a safe pause or deterministic fallback, not an automatic upload.

## Model policy

- Do not bundle model weights in the app package.
- Do not auto-download multi-gigabyte models on mobile data.
- Prefer quantized, task-specific models over a general LLM when a small model is justified.
- Keep model manifests versioned with checksum, license, source, supported runtime, memory estimate, and uninstall path.
- Model output is untrusted draft material; validate against schemas and preserve source provenance.
- On the Redmi reference device, ship with **no LLM enabled by default**. Evaluate compact models only as an opt-in experiment after measuring peak memory, latency, battery, temperature, and failure recovery on the actual device.

## Performance budgets to validate

The following are release targets to measure, not existing test results:
- First meaningful screen: under 2 seconds on reference device after first install.
- Basic text normalization / validation: under 250 ms for a 100 KB input.
- Search over 10,000 compact records: under 500 ms after index warm-up.
- No single foreground operation should block the UI thread for more than 50 ms.
- The user can cancel long jobs; progress reflects completed stages.
- Core read/edit/export remains functional in airplane mode.

## Test protocol

Record exact device model, Android version, physical RAM variant, free storage, browser/WebView version, battery state and ambient/thermal state. Test cold start, warm start, airplane mode, low-storage behavior, app background/resume, process kill during a job, and repeated execution. Report median and p95 across at least 5 runs. Never label a model "supported" based only on parameter count or a synthetic benchmark.

## Research references

- Xiaomi Redmi Note 13 5G specifications and chipset: https://www.mi.com/global/product/redmi-note-13-5g/
- Xiaomi FAQ for CPU/GPU and RAM/storage variants: https://www.mi.com/my/support/faq/details/KA-91453/
- ONNX Runtime mobile optimization and quantization guidance: https://onnxruntime.ai/docs/tutorials/mobile/
- Google LiteRT on-device execution overview: https://developers.google.cn/edge/litert/overview
- LiteRT-LM runtime and supported model/platform overview: https://developers.google.com/edge/litert-lm/overview
