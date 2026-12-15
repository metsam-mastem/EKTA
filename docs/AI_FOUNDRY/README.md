# EKTA AI Foundry

**ID:** EKTA-AIF-0001 · **Version:** 0.1.0 · **Status:** IMPLEMENTATION FOUNDATION  
**Scope:** local model discovery, hardware profiling, source acquisition, model-weight acquisition, offline packaging and verification.

## Mission

AI Foundry is EKTA's governed local-intelligence acquisition and runtime layer. It extends the existing EKTA runtime, Agent Ecosystem, Universal Workbench, Media & Motion Foundry, ImageForge, StickerForge, Vision Intelligence Agent and Local-First/Offline programme. It must not create a parallel agent runtime, media workbench, taxonomy, package policy or knowledge graph.

## What this increment provides

- A machine-readable starter catalog of model families, source repositories, tasks, upstream links and acquisition caveats.
- A standard-library hardware profiler for CPU, RAM, disks and best-effort GPU discovery.
- A source checkout helper that refuses unpinned Git revisions.
- A model acquisition helper built around the official Hugging Face CLI; it records manifests and SHA-256 hashes after download.
- Offline transfer and cold-start instructions.
- Explicit separation between source code, model weights, datasets, runtimes, Python wheels and native tools.
- License, security, provenance and hardware acceptance gates.

## What it does not claim

- No model weights or third-party source repositories are vendored in this commit.
- No external model is installed or executed by CI.
- Catalog entries are discovery candidates, not endorsement, tested compatibility or permission to redistribute.
- Hardware estimates are screening guidance, not a guarantee of inference performance.
- A Git clone or source archive is not an offline model bundle.

## Existing EKTA authorities reused

| Concern | Existing authority |
|---|---|
| Offline independence and acceptance gates | `docs/LOCAL_FIRST_OFFLINE/README.md` |
| Dependency lock, wheelhouse and artifact policy | `config/offline/dependency-policy.json` when PR #244 is merged |
| Media workflows and adapters | `docs/MEDIA_MOTION_FOUNDRY/` |
| Agent lifecycle and governance | `docs/AGENT_ECOSYSTEM/` and `orchestration/agents.yml` |
| Workbench composition and execution boundaries | `docs/UNIVERSAL_WORKBENCH/` |
| Model registry precedent | `projects/jaryan-creative-studio/registries/models.json` |
| Image effects and pixel art | ImageForge (PR #259) |
| Visual understanding and retrieval | `projects/vision-intelligence-agent/` |

## Quick start

From the repository root:

```bash
python tools/ai_foundry/hardware_probe.py --json build/ai-foundry/hardware.json
python tools/ai_foundry/model_fetch.py validate-catalog
python tools/ai_foundry/model_fetch.py verify-bundle --root ./offline-bundle
```

To acquire a model, first install the official `huggingface_hub` CLI in a connected staging environment, then use an explicit upstream repository ID and immutable revision:

```bash
hf download Qwen/Qwen3-4B --revision <immutable-commit-or-tag> --local-dir offline-bundle/models/Qwen3-4B
python tools/ai_foundry/model_fetch.py hash-tree offline-bundle/models/Qwen3-4B --output offline-bundle/manifests/Qwen3-4B.sha256.json
```

Do not replace the revision placeholder with `main` for a release bundle. Review the model card and license before downloading or using the weights.

## Directory contract

```text
offline-bundle/
  README.md
  manifests/
    catalog.json
    source-lock.json
    model-lock.json
    licenses/
    checksums/
  sources/       # exact Git source checkouts; never unpinned
  models/        # separately licensed model weights
  datasets/      # consented/licensed data; never public by default
  runtimes/      # installers or portable runtime packages
  wheelhouse/    # platform-specific, hash-locked Python wheels
  native/        # OS-specific native tools and drivers
  reports/       # hardware, verification, install and test evidence
```

## Operating profiles

- **OFFLINE:** no network access; all required artifacts must already exist and verify locally.
- **LOCAL:** local runtimes and model files; network denied by default.
- **HYBRID:** local core remains authoritative; optional remote adapters may be explicitly enabled.

## Model lifecycle

DISCOVER → REVIEW → PIN REVISION → ACQUIRE → HASH → LICENSE REVIEW → HARDWARE CHECK → INSTALL → SMOKE TEST → REGISTER → BACKUP.

Every transition must leave a machine-readable record. Failed or incomplete states remain visible; no automatic promotion to approved.

## Acceptance criteria

1. Catalog JSON validates and every entry has an upstream source and a review state.
2. Hardware probe runs without third-party Python packages and returns valid JSON.
3. Source acquisition rejects missing or malformed immutable commit IDs.
4. Model acquisition records upstream ID, revision, local path, timestamps, file inventory and SHA-256.
5. Offline verification detects missing or changed files.
6. No model weights, private datasets, secrets or unreviewed binaries are committed to public Git.
7. A clean-machine install is tested with networking disabled before any profile is labelled OFFLINE-READY.

## Related documents

- [Model catalog](MODEL_CATALOG.json)
- [Source register](SOURCE_REGISTER.md)
- [Offline acquisition and transfer](OFFLINE_ACQUISITION.md)
- [Hardware profiling](HARDWARE_PROFILING.md)
- [License and security policy](LICENSE_AND_SECURITY.md)
- [Media & Motion Foundry](../MEDIA_MOTION_FOUNDRY/README.md)
- [Local-first/offline programme](../LOCAL_FIRST_OFFLINE/README.md)
