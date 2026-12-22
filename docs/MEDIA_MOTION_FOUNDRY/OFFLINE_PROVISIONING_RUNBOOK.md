# Media Foundry — Hybrid and Offline Provisioning Runbook

**Status:** PROPOSED runbook; not a claim that a complete offline installer exists.  
**Goal:** provision once while connected, then operate the approved local subset with networking disabled.

## 1. Provisioning phases

### Phase A — Inventory
Capture OS edition/build, CPU architecture, CPU, RAM, GPU/VRAM, driver/runtime, free storage, Python, Git, FFmpeg and available display/audio devices. Save a dated hardware report. Run the existing Media Foundry doctor and EKTA runtime diagnostics.

### Phase B — Base workstation
Install only the selected stable releases of:
- Python runtime compatible with EKTA's pinned dependencies.
- Git.
- FFmpeg build selected for required codecs and licensing.
- Blender LTS.
- Kdenlive.
- Krita.
- OpenToonz or Synfig according to the first 2D workflow.
- Audacity; Ardour only when multitrack DAW requirements justify it.
- Inkscape for vector assets.

Do not install every candidate by default. Record exact version, installer source, SHA-256, license notices and installation test.

### Phase C — AI runtime (optional)
1. Select the backend based on detected GPU vendor, driver and supported PyTorch/runtime build.
2. Install ComfyUI in an isolated environment or approved portable distribution.
3. Pin ComfyUI commit and Python/Torch/CUDA-or-ROCm/MPS stack.
4. Install only reviewed custom nodes from a lock manifest.
5. Import one model at a time; record repository, revision, checkpoint hash, model-card URL, license, quantization, precision, dimensions, frame count and peak memory.
6. Disable partner/API nodes for offline mode and test with network disabled.
7. Add local LLM/ASR/TTS only when needed; model files and voice assets have separate terms.

### Phase D — Offline bundle
Build bundles per OS and architecture. Never copy a virtual environment between platforms. Bundle:
- exact EKTA Git commit or source archive;
- pinned dependency wheels and hashes;
- native installers and checksums;
- adapter manifests and schemas;
- optional model manifests and separately stored model files;
- SBOM, third-party notices and license decisions;
- install, verify, rollback and uninstall scripts.

Store model weights outside Git, preferably on a dedicated data volume. Keep a manifest in Git with relative path, byte size, SHA-256, source, revision, license and verification state.

### Phase E — Offline acceptance
Disconnect networking and verify:
- EKTA starts and local UI opens on loopback.
- Project create/read/update works.
- Existing assets can be browsed and hashed.
- FFmpeg probe and test render work.
- At least one 2D or 3D tool opens and exports a fixture.
- One pinned AI workflow runs if hardware supports it.
- No telemetry, cloud API, external model fetch or hidden network request is required for the selected workflow.
- Logs and provenance manifest are written locally.
- Restore from backup succeeds in a clean workspace.

## 2. Storage layout

```text
EKTA_HOME/
  app/                 # source and pinned runtime
  config/              # non-secret configuration
  data/
    projects/           # project metadata and editable project files
    assets/originals/   # immutable content-addressed imports
    assets/derived/     # proxies, thumbnails, masks, image sequences
    models/             # model weights, outside public Git
    workflows/          # versioned workflow JSON/YAML
    cache/              # disposable render/inference cache
    renders/            # generated outputs
    evidence/           # test logs, provenance, QC
  packages/
    wheels/
    installers/
    checksums/
    licenses/
    sbom/
  backups/
```

## 3. Model and adapter manifest requirements

Each entry records:
- stable ID and semantic version;
- upstream URL and immutable commit/tag;
- binary/checkpoint SHA-256 and size;
- code license and weight license separately;
- model card and restrictions;
- supported OS, architecture, backend and precision;
- minimum measured RAM/VRAM and storage;
- tested resolutions, frame counts and throughput;
- offline behavior and network endpoints;
- custom-node/plugin dependency list;
- security review and acceptance evidence.

## 4. Hybrid routing

Local is always the default. A remote job requires a user-facing confirmation containing provider, exact files/metadata sent, purpose, retention/processing terms, cost, and whether outputs are retained. The orchestrator must support deny, approve once and approved provider profile; never silently fail over to cloud.

## 5. Safety and privacy

- Require rights/consent records for footage, music, images, datasets and voice.
- Do not use voice conversion or cloning without explicit speaker authorization.
- Keep secrets out of logs, prompts, workflow exports and Git.
- Treat third-party workflows and custom nodes as executable code; review and sandbox them.
- Parse media in bounded workers with file-size, duration, frame-count and timeout limits.
- Do not expose local inference or project APIs to LAN/public interfaces without authentication and threat-model review.

## 6. Recovery and update
- Snapshot project DB and manifests before updating.
- Preserve original media; regenerate caches when needed.
- Keep previous pinned runtime and model manifests for rollback.
- Verify checksums after copy/backup.
- Record migration, rollback and restore evidence.
