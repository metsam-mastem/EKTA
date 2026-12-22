# EKTA Game Runtime & Engine Atlas

**ID:** EKTA-GAME-RUNTIME-ATLAS-0001  
**Version:** 0.1.0  
**Status:** PROPOSED / RESEARCHED — architecture extension; no engine adapter is claimed activated  
**Parent subsystem:** EKTA Media & Motion Foundry (EKTA-MEDIA-FOUNDRY-0001)

## 1. Integration decision

Extend Media & Motion Foundry. Do not create a second workbench, project identity, asset registry, model registry, plugin registry, job queue, agent runtime, provenance store or rendering service. Media Foundry remains the canonical project and asset lifecycle. UWIA / EKTA Studio supplies the workspace; existing orchestration and policy services own jobs and permissions; CAEA owns artistic knowledge; ImageForge remains the deterministic raster-effects implementation.

This atlas defines game-specific adapters, runtime contracts, targets and pipelines. Game projects use the existing Media Foundry project envelope and asset provenance, with a versioned game manifest and engine-native project files as subordinate artifacts.

## 2. Capability model

| Domain | Required capabilities | Representative implementation |
|---|---|---|
| 2D game runtime | scene graph/ECS, sprites, tilemaps, input, camera, collision, physics, audio, save state | Godot, Phaser, Defold |
| 2D rendering substrate | batching, atlases, filters, particles, text, render textures | PixiJS |
| 3D runtime | scene graph, materials, lights, skeletal animation, physics, post-processing | Godot, Bevy, Three.js, Babylon.js |
| Procedural graphics | geometry, shaders, noise, fields, particles, instancing | Three.js, WebGPU, Blender |
| Animation | keyframes, curves, skeletal rigs, blend trees, state machines, inverse kinematics | Blender, Godot, OpenBone (candidate) |
| Motion graphics | typography, vector motion, transitions, data-driven animation, compositing | Blender, Motion Canvas / Remotion (candidate adapters) |
| Audio | event-driven playback, spatial audio, mixing, music and SFX | Engine audio subsystem; external DAW adapters |
| Build/export | web, desktop, mobile, package, asset bundle, ROM image | Engine-specific exporters |
| Runtime observability | frame time, CPU/GPU, memory, draw calls, asset residency, dropped frames | Engine profiler + EKTA evidence adapter |

A capability is not implemented merely because an upstream engine supports it. Every integration has a declared adapter state and evidence.

## 3. Engine selection matrix

| Engine / library | Primary role | Best-fit use | Integration state |
|---|---|---|---|
| Godot | complete 2D/3D engine and editor | primary general-purpose authoring/runtime candidate | candidate; not installed or tested here |
| Phaser | JavaScript/TypeScript 2D game framework | web-first games, mobile browser games | candidate |
| PixiJS | high-performance 2D renderer | custom 2D runtime and motion graphics | candidate |
| Three.js | 3D web rendering library | interactive 3D, procedural visuals and web scenes | candidate |
| Babylon.js | 3D web engine | richer 3D runtime and tooling | candidate |
| Bevy | Rust ECS game engine | code-first native/desktop game systems | candidate |
| Defold | compact cross-platform game engine | lightweight 2D/mobile/web games | candidate |
| Blender | content creation and offline rendering | 3D assets, rigging, simulation, animation, rendering | candidate; already listed in Media Foundry |
| Motion Canvas | code-driven vector animation | programmatic explainers and motion graphics | candidate; API/version review required |
| Remotion | React-driven video composition | data-driven video and templated media | candidate; licensing/renderer review required |

Selection policy: prefer one primary engine per deliverable, not one engine for every domain. Use Godot as the general-purpose authoring candidate, Phaser as the fast web 2D candidate, PixiJS as the rendering substrate when a custom runtime is justified, Three.js/Babylon.js for web 3D, and Bevy for Rust-native experiments. Do not embed all engines in one runtime.

## 4. Runtime contract

An adapter must expose a stable, engine-neutral descriptor:

- adapter_id, adapter_version, engine_name, engine_version, platforms
- capabilities[], input_formats[], output_formats[]
- executable, launch_args, working_directory_policy
- health_check, build, run, render, cancel, collect_evidence
- network_policy, resource_limits, license_expression, license_evidence
- asset_manifest, artifact_manifest, logs, exit_code, duration_ms

The orchestrator invokes adapters as isolated processes or explicitly sandboxed browser workers. It must not execute arbitrary project scripts during intake. Use allowlisted executable paths, argument arrays (never shell-concatenated strings), bounded environment variables, timeouts, cancellation, output-directory confinement and CPU/RAM/GPU limits.

## 5. Game project manifest

The Media Foundry project remains authoritative for project ID, assets, rights, hashes and lineage. A subordinate game.project.json declares:

- schema version and stable game ID;
- engine adapter ID and pinned engine version;
- target profiles (web, desktop, Android, retro-ROM);
- logical resolution, aspect ratio, target frame rate and input map;
- scenes, entry scene, asset references and resource budgets;
- build presets, output formats and test profiles;
- required licenses and rights status.

Native project files remain intact. The manifest references content-addressed Media Foundry asset IDs and never duplicates asset bytes.

## 6. Runtime and performance requirements

- Fixed-step simulation with accumulator; rendering may interpolate between simulation states.
- Explicit update order: input → simulation → physics → animation → audio events → render → telemetry.
- Deterministic random seed and replayable input log for reproducible bug reports where feasible.
- Asset streaming, texture atlases, audio streaming and lazy scene loading.
- Frame-time budgets are target-specific; report median, p95 and p99, not average FPS alone.
- Avoid unbounded allocations in hot loops; pool short-lived objects where profiling demonstrates value.
- GPU capability detection must be runtime-based; WebGPU must have a WebGL2 or Canvas fallback where supported by the selected engine.
- Accessibility: keyboard/gamepad remapping, readable UI, captions, reduced motion and scalable interface.

No generic performance figure is asserted. Benchmark on the actual device and browser/driver combination.

## 7. Build and delivery targets

| Target | Packaging | Verification |
|---|---|---|
| Browser | static HTML/CSS/JS, WebGL2/WebGPU | browser smoke, console errors, input, asset loading, frame-time trace |
| PWA | static app + manifest + service worker | offline reload, cache integrity, update/rollback |
| Desktop | engine-native package | launch, filesystem confinement, input/audio, clean-machine smoke |
| Android | engine-supported APK/AAB | install, launch, touch/controller, lifecycle, package inspection |
| Retro console | ROM image + symbols/map + source manifest | emulator boot, region/TV mode, input, frame pacing, ROM checksum |

## 8. Security, rights and provenance

Treat project files, shaders, scripts, plugins, asset packs, ROMs and model weights as untrusted. No script execution on import. Do not commit proprietary SDKs, copyrighted game ROMs, BIOS files, commercial assets or third-party model weights. Store source URL, creator, license, attribution, retrieval date, permitted use, SHA-256 and transformations. A tool's source-code license does not grant rights to generated game content or third-party assets.

## 9. Acceptance gates

1. Adapter discovery is read-only and reports DETECTED, NOT_INSTALLED, VERSION_UNKNOWN or BLOCKED.
2. Build jobs use pinned versions and isolated output directories.
3. Build output is accompanied by logs, exit status, hashes and toolchain manifest.
4. A sample project builds without network after provisioning.
5. Web build passes browser smoke and accessibility checks.
6. Retro build produces a ROM only when the licensed toolchain is present; emulator and hardware tests are separately reported.
7. No engine is labeled VALIDATED without exact-version tests and reproducible evidence.
8. Media Foundry asset IDs, rights and provenance remain canonical.

## 10. References

- Godot: https://godotengine.org/
- Phaser: https://phaser.io/
- PixiJS: https://pixijs.com/
- Three.js: https://threejs.org/
- Babylon.js: https://www.babylonjs.com/
- Bevy: https://bevyengine.org/
- Defold: https://defold.com/
- Blender: https://www.blender.org/
- Motion Canvas: https://motioncanvas.io/
- Remotion: https://www.remotion.dev/

Accessed 2026-12-20. Recheck exact releases, platform support, license and security advisories before adapter activation.


## Implemented foundation entry point

The shared game-development workbench and curated tool registry are now organized under [EKTA GameFoundry](../GAMEFOUNDRY/README.md). The registry and runtime doctor are catalog/discovery-only; no external engine adapter is claimed installed or build-verified. Existing playable browser game: [EKTA World Retro](../../apps/ekta-world-retro/index.html).
