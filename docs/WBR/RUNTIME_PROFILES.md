# WBR Runtime Profiles: Offline, Hybrid and Online

**Status:** Architecture and deployment requirements; end-to-end operation NOT RUN.

## Shared contract

All profiles use `schemas/wbr-task.schema.json`, the same task identity, operation vocabulary, artifact manifest, digest format and result semantics. A runtime profile selects model, storage, executor, network and synchronization adapters. It does not fork the product codebase.

## A. Fully offline profile

### Topology

`Local UI / CLI / MCP client → loopback WBR Gateway → local Job Ledger → local Worker → local Artifact Store`

The model endpoint is local (for example Ollama or llama.cpp server), or a deterministic producer is used for non-AI tests. All dependencies and model weights must already be present before network isolation.

### Requirements

- Local Linux/Windows/macOS host; Android/Termux is a constrained target and requires a separate compatibility qualification.
- Python 3.11+, EKTA runtime dependencies in a wheelhouse, Git and local workspace.
- Local inference runtime plus a legally usable model file, tokenizer and configuration; model memory/latency depends on quantization, context length and hardware.
- Pre-pulled and digest-pinned OCI images, or a no-container process adapter with OS sandboxing.
- Local package caches, SDKs, compilers, fonts, datasets and model assets required by each toolchain.
- Local job database and artifact filesystem; encrypted backup where data sensitivity requires it.
- Network disabled at execution time; DNS, telemetry and update checks blocked and verified.

### Offline preparation sequence

1. Download source, packages, wheels, model weights and container images while connected.
2. Verify upstream licenses, version pins, checksums and signatures.
3. Generate an offline manifest and SBOM; store all required assets locally.
4. Export OCI images and wheelhouse to removable/local storage.
5. Disconnect networking and install from the prepared cache.
6. Run acceptance tests with outbound network blocked.
7. Record missing dependencies as BLOCKED rather than silently fetching them.

### Constraints

No live web research, remote API inference, remote GitHub operations or cloud GPU is available while disconnected. A fully offline model is bounded by local RAM/VRAM and compute. Large models may be impractical on mobile hardware.

## B. Hybrid profile

### Topology

`Local WBR Control Plane + Local Artifact Store ↔ authenticated remote Model API / optional remote Worker`

### Requirements

- Local persistent queue and canonical local workspace.
- Provider adapters for local models and selected cloud models.
- Explicit data classification and per-destination egress allowlists.
- Approval before private source, logs, datasets or secrets leave the local host.
- Retry-safe sync journal, immutable artifact digests and conflict-aware reconciliation.
- Local mode remains usable when the remote model/provider is unavailable.
- Remote execution is optional and receives a minimal, revision-pinned work package.

### Recommended default

Keep repository checkout, file writes, test evidence and final artifacts local. Send only task context needed by the selected model. Prefer remote inference over remote source execution until there is a measured need for cloud compute.

## C. Fully online profile

### Topology

`Model Provider → authenticated WBR Gateway → remote Job Ledger / Scheduler → isolated remote Worker → Artifact Store`

### Requirements

- TLS, authenticated clients, scoped service identities, key rotation and rate limits.
- Isolated per-job workspaces and worker identity.
- Egress policy, dependency proxy/cache and supply-chain verification.
- Durable queue, lease expiry, cancellation and bounded retries.
- Encrypted object storage, retention policy and signed artifact manifest.
- Observability, abuse controls, quotas and cost attribution.
- Data residency and provider terms review before private data transfer.

Online does not mean public. The API must remain private and deny-by-default.

## Resource sizing (planning estimates, not benchmarks)

- 2 vCPU / 4 GB RAM: API, queue and small text/file transformations.
- 4 vCPU / 8 GB RAM: small concurrent jobs and lightweight test/build tasks.
- 8 vCPU / 16 GB RAM: more comfortable multi-worker builds, subject to disk and CPU generation.
- Local model inference: size from model quantization, context and measured tokens/sec; do not infer capacity from RAM alone.
- Android phone: control client and small local tasks first; qualify sustained thermals, memory pressure and storage before promoting to worker.

## Mode acceptance

- Offline: complete a clean install and task run with all outbound networking blocked.
- Hybrid: disconnect provider, prove local task path still works, then verify approved remote inference and sync.
- Online: validate TLS/auth, isolation, egress denial, quotas, cancellation, recovery and artifact integrity.
