# GameFoundry Architecture
**ID:** EKTA-GAMEFOUNDRY-ARCH-0001

## 1. Position in EKTA
GameFoundry is a domain module under Media & Motion Foundry. It must not create parallel project, asset, workflow, plugin, model, identity or artifact registries. It adds game-specific schemas and adapters to the existing platform.

```text
EKTA Workbench / GameFoundry UI
        |
Project Manifest + Engine/Tool Registry
        |
Policy & Rights Gate ---- Asset Provenance / Content Store
        |
Adapter Manager (read-only discovery; later isolated execution)
        |
Build / Test / Preview / Profile / Package
        |
Artifact Registry + Evidence + Change Ledger
        |
Web / PWA / Desktop / Android / Retro-ROM delivery
```

## 2. Functional planes
- **Knowledge plane:** engine atlas, tutorials, design patterns, API references, standards and source provenance.
- **Authoring plane:** project templates, GDD, level/scene design, scripting, asset browser and timeline.
- **Execution plane:** engine adapters, build workers, preview runtimes, emulators and test runners.
- **Delivery plane:** signed/hashed artifacts, platform packages, release notes, compatibility matrix and rollback.
- **Governance plane:** licensing, security, reproducibility, privacy, dependency and provenance checks.

## 3. Adapter contract
Every adapter descriptor must declare:
- stable `adapter_id`, semantic version and supported engine versions;
- executable and allowed argument schema;
- supported operating systems and export targets;
- capabilities: 2D, 3D, physics, audio, animation, networking, editor, headless build;
- project formats and output artifact types;
- health/version check and sample build procedure;
- license expression and upstream source;
- network, filesystem and resource requirements;
- known limitations and evidence references.

The first implementation deliberately performs discovery only. It never invokes a detected executable. Build/run methods must be implemented in a later isolated worker and reviewed before activation.

## 4. Game project envelope
Each game project uses EKTA's project identity and asset store plus a versioned `game.project.json`:
```json
{
  "schema_version": "1.0",
  "game_id": "com.example.game",
  "title": "Example Game",
  "engine": {"adapter_id": "godot", "version": "PINNED_VERSION"},
  "targets": ["web"],
  "entry_scene": "res://scenes/main.tscn",
  "logical_resolution": [1280, 720],
  "target_fps": 60,
  "input_map": {},
  "assets": [],
  "build_profiles": [],
  "tests": [],
  "rights_record": "REQUIRED"
}
```
This is an illustrative contract, not a valid native project for every engine. Native project files remain authoritative for engine-specific settings.

## 5. Runtime lifecycle
`DISCOVER → VALIDATE → RESOLVE_DEPENDENCIES → BUILD → SMOKE_TEST → PREVIEW → PROFILE → PACKAGE → VERIFY → RELEASE`

Every state transition stores a timestamp, toolchain identity, input/output hashes, logs, exit status and evidence. A failed stage preserves its inputs and prior outputs. Retries must be idempotent or explicitly create a new attempt.

## 6. Isolation and security
- Never execute imported project code during indexing, preview generation or dependency scanning.
- Use fixed executable allowlists; do not concatenate shell commands.
- Use isolated temporary workspaces and restrict output paths.
- Set CPU, RAM, GPU, disk, process and wall-clock limits.
- Deny network by default; allow declared, audited endpoints only during provisioning.
- Treat plugins, scripts, shaders, mods, save files and asset packs as untrusted.
- Do not store credentials in project files or build logs.
- Scan archives for path traversal, symlinks, oversized expansion and malicious content.
- Require explicit provenance and license review before redistribution.

## 7. Offline and hybrid behavior
Offline mode supports catalog, docs, local projects, browser-native game previews and already provisioned tools. Hybrid mode may fetch pinned engine/toolchain packages and upstream docs through a controlled cache. No cloud dependency is required to launch the current HTML5 sample.

## 8. Non-goals
No universal engine abstraction that erases native features; no automatic conversion guarantee; no bundling every engine; no arbitrary code execution in the UI process; no unverified console export; no claim that browser canvas emulates console hardware.
