# EKTA AI Foundry

**ID:** EKTA-AIF-0001 · **Version:** 0.1.0 · **Status:** IMPLEMENTATION FOUNDATION  
**Scope:** local model discovery, hardware profiling, source acquisition, model-weight acquisition, offline packaging and verification.

## Mission

AI Foundry is EKTA's governed local-intelligence acquisition and runtime layer. It extends the existing EKTA runtime, Agent Ecosystem, Universal Workbench, Media & Motion Foundry, ImageForge, StickerForge, Vision Intelligence Agent and Local-First/Offline programme. It must not create a parallel agent runtime, media workbench, taxonomy, package policy or knowledge graph.

## What this increment provides

- A machine-readable starter catalog of model families, source repositories, tasks, upstream links and acquisition caveats.
- A standard-library hardware profiler for CPU, RAM, disks and best-effort GPU discovery.
- A source checkout helper that refuses unpinned Git revisions.
- An explicit model acquisition command that wraps the official Hugging Face CLI only after a lock entry has an immutable revision, a reviewed license and a manual approval flag; it records provenance and SHA-256 hashes.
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
| Dependency lock, wheelhouse and artifact policy | `config/offline/dependency-policy.json` (merged in PR #269) |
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
```

To acquire a model, create the bundle manifest directory and copy the example lock: Fill in the exact repository ID and 40-character commit SHA, record the model-specific license review, set `license_reviewed` and `approved_for_acquisition` to `true`, and write a human-readable `license_review_note`. The example is intentionally unapproved. Then install the official Hugging Face CLI in a connected staging environment and run:

```bash
mkdir -p offline-bundle/manifests
cp docs/AI_FOUNDRY/model-lock.example.json offline-bundle/manifests/model-lock.json
# Edit model-lock.json and complete the human review fields before continuing
python tools/ai_foundry/model_fetch.py acquire-model --lock offline-bundle/manifests/model-lock.json --model-id qwen3-4b --bundle-root offline-bundle
python tools/ai_foundry/model_fetch.py verify-bundle --root offline-bundle
```

The command refuses branch names, tags, unreviewed licenses, missing approvals, unsafe paths and overwrites. It does not evaluate whether a license review is legally correct; the reviewer remains responsible. Never place tokens in Git or command arguments.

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

DISCOVER → REVIEW → LICENSE REVIEW → PIN REVISION → ACQUIRE → HASH → HARDWARE CHECK → INSTALL → SMOKE TEST → REGISTER → BACKUP.

Every transition must leave a machine-readable record. Failed or incomplete states remain visible; no automatic promotion to approved.

## Acceptance criteria

1. Catalog JSON validates and every entry has an upstream source and a review state.
2. Hardware probe runs without third-party Python packages and returns valid JSON.
3. Source acquisition rejects missing or malformed immutable commit IDs.
4. Model acquisition runs only from a reviewed lock entry and records upstream ID, immutable revision, local path, license-review note, timestamp, file inventory and SHA-256.
5. Offline verification detects missing or changed files.
6. No model weights, private datasets, secrets or unreviewed binaries are committed to public Git.
7. A clean-machine install is tested with networking disabled before any profile is labelled OFFLINE-READY.

## Acquisition portfolio

- [Acquisition operations atlas](ACQUISITION_OPERATIONS_ATLAS.md)
- [Machine-readable acquisition portfolio](ACQUISITION_PORTFOLIO.json)

## Related documents

- [Model catalog](MODEL_CATALOG.json)
- [Source register](SOURCE_REGISTER.md)
- [Offline acquisition and transfer](OFFLINE_ACQUISITION.md)
- [Hardware profiling](HARDWARE_PROFILING.md)
- [Governed Agent Inference Adapter](AGENT_INFERENCE_ADAPTER.md)
- [License and security policy](LICENSE_AND_SECURITY.md)
- [Media & Motion Foundry](../MEDIA_MOTION_FOUNDRY/README.md)
- [Local-first/offline programme](../LOCAL_FIRST_OFFLINE/README.md)
