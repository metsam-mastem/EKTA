# Internet Resource Acquisition & Optimization Engine (IRAOE)

**Version:** 0.1.0  
**Status:** Initial CLI implementation and manifest contract; runtime acceptance pending.  
**Execution profile:** Cross-platform Python 3.11+, local-first, hybrid-capable.

## Purpose

IRAOE reduces avoidable network transfer and repeated acquisition. It does not bypass carrier billing, content restrictions, authentication, or provider limits. First-time transfer still consumes network traffic. Savings come from bounded acquisition, resumable partial transfers, local reuse, explicit cache policy, and avoiding duplicate downloads.

## Integration boundaries

- Git repositories and GitHub source snapshots: intended adapter targets are EKTA's repository-intelligence and Hugging Face resource-worker integrations. Those are separate workstreams; this v0.1 HTTP engine does not yet invoke them.
- Direct HTTPS resources: use tools/internet_resource_acquisition.py.
- Canonical knowledge: retain in the existing EKTA Git-native stores and registries.
- Derived artifacts: place in a user-selected output directory; do not commit bulk third-party archives by default.
- Synchronization: follow [EKTA Hybrid Runtime](../../docs/RUNTIME_MODES/HYBRID_SYNC.md).

## Current CLI

Validate and inspect the plan without network access:

    python tools/internet_resource_acquisition.py --plan

Acquire only resources explicitly listed in the manifest:

    python tools/internet_resource_acquisition.py --download \
      --output-dir build/internet-resource-acquisition \
      --rate-limit-bps 262144

The example rate limit is 256 KiB/s. Use 0 for no application-level rate limit. The limit is applied per resource transfer, not as a global multi-process traffic shaper.

Manifest: [resource-manifest.json](registry/resource-manifest.json)  
Contract: [internet-resource-acquisition-manifest.schema.json](../../schemas/internet-resource-acquisition-manifest.schema.json)

## Implemented behavior

- HTTPS-only resource URLs and exact hostname allowlists.
- Credential-free URLs; redirects must remain HTTPS and within the allowlist.
- Manifest validation, unique IDs and path-traversal rejection.
- Bounded transfer size per resource.
- HTTP Range resume when the server supports it and a stable ETag or Last-Modified validator is available; a full response safely restarts the partial file.
- ETag-based If-Range when available.
- SHA-256 verification when an expected digest is supplied.
- Atomic finalization from .part to destination.
- Existing destinations are not overwritten; matching expected hashes are reported as cached.
- JSON acquisition report with per-resource status.
- Downloaded content is never executed.

## Important limits

- No arbitrary URL ingestion, browser scraping, paywall bypass, CAPTCHA bypass, credential harvesting or proxy/VPN circumvention.
- No global OS-level traffic shaping; the current rate limit applies to a single worker process and each transfer.
- No automatic license approval. Review source terms and redistribution rights before adding a resource.
- No automatic GitHub commit, push, publication or cloud upload.
- No guarantee that every server supports byte ranges or stable ETags.
- A SHA-256 digest proves byte identity, not source authenticity; use signed checksums or trusted release metadata when available.
- The initial manifest is intentionally empty. Populate it with reviewed sources; do not turn a broad crawler on by default.

## Evidence and status

| Capability | State |
|---|---|
| Manifest parser and planner | IMPLEMENTED |
| HTTP(S) bounded downloader | IMPLEMENTED in source; focused runtime tests pending |
| Resume / Range handling | IMPLEMENTED in source; server compatibility NOT_RUN |
| SHA-256 verification | IMPLEMENTED in source; runtime verification NOT_RUN |
| Cross-platform execution | NOT_RUN on Windows, Linux, Android/Termux |
| Carrier-level billing reduction | NOT GUARANTEED; depends on avoided bytes and operator tariff rules |
| GitHub resource acquisition | Delegated to existing integrations; do not duplicate |
| Full web crawler / browser acquisition | NOT IMPLEMENTED |

## Security and operations

Treat remote responses and archives as untrusted. Extract archives only in a separate bounded extraction stage with path traversal, symlink, file-count, expanded-size and compression-ratio controls. Never execute downloaded source code as part of acquisition. Keep credentials outside manifests and Git. Use only public resources or explicitly authorized authenticated adapters.