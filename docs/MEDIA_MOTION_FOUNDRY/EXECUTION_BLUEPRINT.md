# EKTA Media & Motion Foundry — Execution Blueprint

**ID:** EKTA-MEDIA-FOUNDRY-EXEC-0001  
**Version:** 1.0.0  
**Status:** PROPOSED / RESEARCHED; implementation evidence remains subsystem-specific  
**Profile:** Hybrid, local-first, all creative domains, desktop + local web UI, hardware unknown  
**Authority:** `AGENTS.md`, EKTA Unified Architecture, Engineering Fabric, Runtime Modes, UWIA, CAEA, Media & Motion Foundry, JARYAN Creative Studio.

## 1. Executive decision

Extend the existing Media & Motion Foundry and JARYAN Creative Studio. Do not create a second media workbench, taxonomy, agent runtime, model registry, plugin registry, or image-effects engine. Reuse:
- Media Foundry for project intake, immutable asset provenance, validation and the bounded FFmpeg renderer.
- JARYAN for project metadata, product/API contracts, model and agent registries.
- CAEA / Creative Arts Atlas for artistic knowledge and competency taxonomy.
- UWIA / EKTA Studio for the desktop + web workspace.
- Plugin Orchestration and Agent Ecosystem for governed agent and adapter execution.
- ImageForge for deterministic raster effects; do not duplicate it.

The execution objective is to connect mature external creative tools through explicit adapters while EKTA owns project identity, provenance, orchestration, policy, workflow definitions, quality evidence and delivery manifests.

## 2. User configuration

| Setting | Selected value | Engineering consequence |
|---|---|---|
| Execution | Hybrid | Local is default; remote/cloud is optional and policy-gated |
| Scope | Film, animation, motion, VFX, audio, AI, documentation | Full media pipeline, delivered incrementally |
| Priority | All | Build a vertical slice spanning domains rather than a single isolated editor |
| Hardware | Unknown | Begin with capability detection and CPU-safe tools; defer model selection |
| Interface | Both | One local API and shared project store; desktop shell and responsive local web client |

## 3. Logical architecture

```text
Desktop shell / Local Web UI / CLI
              |
       EKTA Studio + UWIA
              |
     Media Project API (loopback)
              |
  Project Store + Asset/Provenance Store
              |
  Workflow Orchestrator + Job Queue
              |
  Policy / Permission / Resource Broker
      |          |           |
  Native apps  Local AI   Optional Remote Providers
  adapters     adapters   (explicit opt-in)
      |          |           |
  Blender     ComfyUI      Provider API adapters
  Kdenlive    local models  no silent upload
  Krita       ASR/TTS
  OpenToonz
  Ardour
  FFmpeg
  Natron
              |
 Timeline / Compositing / Audio Mix / Render
              |
 QC + Rights + Provenance + Delivery Package
```

### 3.1 Trust boundaries

1. Browser clients may access only the loopback-bound application API unless hardened remote access is explicitly enabled.
2. Adapters execute as separate local processes with allowlisted executable paths, arguments, working directories, environment, timeout, cancellation and resource ceilings.
3. AI model servers bind to loopback by default. Remote inference requires per-job user consent and a data-egress disclosure.
4. Untrusted media is parsed in a restricted worker. Do not execute embedded scripts, macros, custom nodes or project hooks on ingest.
5. Model weights, private media, voice samples, source footage and datasets are not committed to public Git.
6. Credentials are stored outside the repository in OS credential storage or an encrypted local secret store.

## 4. Core services and contracts

| Service | Responsibility | Current baseline |
|---|---|---|
| Project service | Create/read/update project metadata with revision control | JARYAN metadata service documented |
| Media intake | Immutable content-addressed asset ingest, SHA-256, path safety | Media Foundry v0.1 documented |
| Media validation | Schema and asset integrity checks | Media Foundry v0.1 documented |
| Render MVP | Sequential still/video silent rough cut via optional FFmpeg | Implemented scope; real-media run not evidenced |
| Adapter manager | Discover, health-check, launch, monitor and stop tools | Candidate / requires implementation |
| Model registry | Version, revision, license, checksum, hardware profile and provenance | JARYAN registry exists; needs media model expansion |
| Workflow engine | DAG, dependencies, retry, cancellation, checkpoint, artifacts | Proposed integration with existing orchestration |
| Timeline | EKTA project timeline and OTIO bridges | Decision open; OTIO does not contain media essence |
| QC service | Technical and visual/audio acceptance checks | Proposed |
| UI | Desktop and responsive local web | Existing EKTA Studio/UWIA composition; media UI incomplete |

## 5. Canonical project lifecycle

`IDEA → BRIEF → RIGHTS_REVIEW → PREPRODUCTION → ASSET_INGEST → PRODUCTION → EDIT → SOUND → VFX → COLOR → QC → DELIVERY → ARCHIVE`

Every transition records actor/agent, timestamp, input IDs, output IDs, tool/model revision, configuration, rights state, warnings, logs and evidence. A failed stage retains intermediate artifacts and may be resumed without rerunning completed upstream stages.

## 6. Workflow families

### Film / live action
Brief → research → screenplay → breakdown → shot list → storyboard → schedule → footage ingest → proxy generation → editorial timeline → sound edit → VFX → color → captions → mastering → QC → archive.

### 2D animation
Concept → character/style sheets → storyboard → animatic → backgrounds/props → frame-by-frame or cut-out rig → animation → cleanup → compositing → dialogue/lip sync → sound → render.

### 3D animation / CGI
Concept → modeling → topology/UV → materials → rig → layout → blocking → spline/polish → lighting → simulation → render passes → compositing → sound → QC.

### Motion graphics
Brief → design system → typography/vector assets → styleframes → timing/easing → keyframes/procedural motion → transitions → audio sync → multi-format render.

### Image-to-motion
Image intake → rights review → segmentation/layer extraction → depth/pose/mask analysis → choose deterministic rig/parallax or generative video → motion generation → temporal repair/interpolation → composite → sound → QC.

### Audio
Record/import → rights/consent → cleanup → edit → Foley/SFX/music/voice → stems → mix/master → loudness/peak checks → delivery.

### AI-assisted production
Brief → permitted-data check → model selection → local/remote route selection → pinned workflow → inference → candidate review → editorial refinement → provenance capture → delivery. Cloud calls are never implicit.

## 7. Timeline and interchange

Keep EKTA's project manifest authoritative. Use OpenTimelineIO as an interchange bridge for editorial cut data where adapters exist. OTIO represents editorial structure and references media externally; it is not a container for the actual audio/video essence. Preserve native editor project files and produce a conversion-loss report on import/export. Do not claim lossless round-tripping until verified by golden fixtures.

## 8. Hybrid execution policy

| Job class | Default route | Remote route |
|---|---|---|
| Documentation, metadata, scripts | Local CPU | Not needed |
| Image editing, vector, 2D drawing | Local app | Not needed |
| Basic encoding/proxy/thumbnail | Local FFmpeg | Optional worker |
| 3D render | Local Blender | Optional trusted render worker |
| Local LLM / embeddings | Local model runtime | Optional provider with consent |
| Heavy video generation | Local if profiled and feasible | Explicit user opt-in only |
| Voice cloning / identity media | Local, consent-gated | Disabled by default |
| Backup/sync | Local first | Encrypted user-controlled target |

Remote providers receive only the minimum job payload after a confirmation screen identifies the files, provider, purpose, retention terms and expected cost. No private asset is uploaded merely because a local model is too large.

## 9. Hardware discovery before model installation

The first-run doctor must report OS, architecture, Python, CPU logical/physical cores where available, RAM, free disk, GPU vendor/model, driver, runtime backend, VRAM and supported acceleration. It must not infer capability from a GPU name alone.

Suggested profile bands (planning only; not guaranteed model compatibility):
- Edge/basic: CPU workflows, docs, lightweight media conversion, small quantized models.
- Creator desktop: 16–32 GB RAM and a supported GPU for selected image/video models.
- AI workstation: 32–64 GB RAM and larger VRAM for higher-resolution or longer generative workloads.
- Remote worker: separately managed compute node with authenticated job broker.

No GPU purchase is recommended before workload benchmarks. Each model needs a measured memory and throughput record.

## 10. Acceptance criteria for the first integrated vertical slice

1. Create a project from both UI and CLI using the same API.
2. Ingest a still image, short video and WAV; originals remain immutable and hash-verified.
3. Generate a storyboard/shot manifest from a template (human-authored or local LLM assisted).
4. Produce a short animated shot using Blender or a 2D engine.
5. Add a motion-graphics title and a sound track.
6. Assemble a timeline and render a playable MP4 through FFmpeg.
7. Save editable native project files and all source assets.
8. Generate a machine-readable provenance manifest and QC report.
9. Demonstrate operation with network disabled after provisioning.
10. Demonstrate that cloud inference is not invoked without explicit opt-in.

## 11. Status discipline

Use only repository evidence to set statuses. This blueprint is not proof that all adapters, models, UIs or offline bundles are implemented. The current bounded Media Foundry MVP is not a full editor or AI video factory. Record future work as PROPOSED until code, tests and reproducible evidence exist.
