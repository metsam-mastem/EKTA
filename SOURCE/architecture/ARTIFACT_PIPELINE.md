# SOURCE Artifact Pipeline Architecture

**Status:** Architecture proposal for implementation  
**Scope:** Hybrid artifact intake, caching, offline bundles and runtime profiles.

## Design decision

Use a thin EKTA control plane over specialized upstream storage/download protocols. Do not build a replacement model hub, package manager, OCI registry or data-versioning engine.

## Logical components

```text
EKTA SOURCE Registry (canonical metadata + policies)
        |
        v
Resolver / Policy Gate
  |       |        |          |
  |       |        |          +-- Git release / source adapters
  |       |        +-- Hugging Face Hub adapter
  |       +-- DVC metadata / remote adapter
  +-- OCI / ORAS artifact adapter
        |
        v
Content-addressed local cache
  |-- blobs/sha256/<digest>
  |-- repositories/<source-id>/<revision>
  |-- models/<model-id>/<revision>
  |-- datasets/<dataset-id>/<revision>
  |-- packages/<ecosystem>/<platform>
        |
        v
Offline bundle assembler
  |-- bundle manifest + lockfile
  |-- license / NOTICE / provenance
  |-- SBOM / vulnerability report (when available)
  |-- runtime profile + launch scripts
        |
        v
Offline verifier -> runtime launcher -> workload test
```

## Protocol adapters

### Hugging Face Hub

Use the official Hub client/CLI for model, dataset and Space metadata and revision-pinned downloads. Prefer filtered downloads over cloning entire repositories. Preserve Hub cache metadata where useful; use local cache verification and record immutable revision IDs. The HF cache is a cache, not the EKTA canonical registry.

### DVC

Use DVC for versioned large datasets and ML artifacts where a project benefits from Git-tracked DVC metadata and configurable remotes, including local filesystem or self-hosted storage. DVC is optional; do not require it for every binary or model.

### OCI / ORAS

Use ORAS with OCI-compatible registries for portable distribution of bundles, model packages, datasets, SBOMs, signatures and provenance attachments. Define EKTA-specific artifact media types and keep artifacts content-addressed. OCI is particularly useful for server/Linux/Windows distribution; it is not assumed to be installed on Android/Termux.

### Git and release assets

Use immutable Git commits for source. Use release assets only when a release artifact is published and platform compatibility is known. Do not treat a moving branch or latest URL as reproducible.

## Cache layout

The canonical cache key is SHA-256 of artifact bytes, while the manifest also records upstream identity and revision:

    SOURCE/cache/sha256/ab/cdef...

The implementation should support:
- deduplication by digest across models and projects;
- resumable downloads and atomic finalization;
- per-artifact maximum size and free-space preflight;
- safe archive extraction (path traversal and symlink checks);
- quarantine before verification;
- read-only cache objects after successful verification;
- offline export/import without network dependencies.

The actual large cache should live outside the Git repository by default. Git stores references and manifests only.

## Bundle contract

An offline bundle must contain:
1. bundle.json with exact resource IDs, revisions, artifact paths, byte sizes and SHA-256 digests;
2. licenses/ with all required license and notice texts;
3. lockfiles/ for package/runtime dependencies;
4. runtimes/ or an explicit compatible-runtime requirement;
5. models/ and datasets/ only where redistribution and license terms permit;
6. profiles/ with platform/architecture/accelerator constraints;
7. verify.sh and verify.ps1 or equivalent cross-platform verification commands;
8. test report proving the named workload runs without network access.

## Platform profiles

- Android/Termux: ARM64 first; CPU inference and Android-specific runtimes; no assumption that desktop CUDA or ROCm packages work.
- Linux: CPU baseline plus optional CUDA/ROCm/oneAPI profiles.
- Windows: native and WSL2 profiles kept distinct.
- Server: OCI distribution, GPU driver/runtime constraints and multi-user isolation.

A single universal installer is not realistic. Use a shared manifest with platform-specific dependency and runtime profiles.

## Safety and execution boundaries

Downloaders never execute artifacts. Installers require an explicit operator invocation. Agent, workflow, plugin and physical-device adapters remain disabled until their permissions, sandbox and verification contracts are implemented. Physical actuators, firmware flashing and CNC/robot motion remain separately gated.

## Evidence references

- Hugging Face Hub download and cache documentation: https://huggingface.co/docs/huggingface_hub/main/guides/download and https://huggingface.co/docs/huggingface_hub/en/guides/manage-cache
- ORAS OCI artifact and cache documentation: https://oras.land/docs/ and https://oras.land/docs/how_to_guides/pushing_and_pulling/
- DVC remote storage and data versioning: https://doc.dvc.org/user-guide/data-management/remote-storage and https://doc.dvc.org/user-guide/
- ComfyUI offline operation and model-path configuration: https://github.com/Comfy-Org/ComfyUI
- Android local-agent candidate requiring independent audit: https://github.com/aether-aiagent/aether
- Android local inference client candidate requiring independent audit: https://github.com/blorpleapp/blorple

These references support architecture choices, not a claim that the listed projects have passed EKTA license, security or runtime validation.