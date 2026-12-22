# GameFoundry Runtime & Execution Environment
**ID:** EKTA-GAMEFOUNDRY-RUNTIME-0001

## Runtime classes
| Class | Purpose | Current EKTA state |
|---|---|---|
| Browser-native | open offline HTML5 game or tool | AVAILABLE: EKTA World Retro |
| Web engine runtime | run Phaser/Pixi/Babylon/Three projects | CATALOGED; adapters NOT IMPLEMENTED |
| Native engine editor | author in Godot/Unity/Unreal/Defold | catalog + read-only PATH discovery only |
| Headless build worker | reproducible export/test without UI | PROPOSED |
| Desktop runtime | run packaged desktop games | PROPOSED |
| Android runtime | install/test APK/AAB on emulator/device | existing EKTA Android build infrastructure exists; game-specific adapter NOT IMPLEMENTED |
| Retro emulator | run ROMs for target-specific QA | PROPOSED; emulator/license/platform review required |

## Available now
- Offline launcher: `apps/gamefoundry/index.html`.
- Existing playable game: `apps/ekta-world-retro/index.html`.
- Catalog CLI: `PYTHONPATH=runtime python -m ekta_runtime.gamefoundry list`.
- Safe local discovery: `PYTHONPATH=runtime python -m ekta_runtime.gamefoundry doctor`.

The doctor checks whether configured executable names exist on PATH. It intentionally does not run version commands, execute project code, install packages or prove the detected tool works.

## Proposed execution service
A future worker accepts a validated job envelope:
```json
{
  "job_id": "uuid",
  "project_id": "ekta-project-id",
  "adapter_id": "godot",
  "engine_version": "PINNED_VERSION",
  "operation": "build",
  "target": "web",
  "input_manifest_hash": "sha256:...",
  "workspace": "isolated-job-workspace",
  "output_dir": "confined-job-output",
  "timeout_seconds": 900,
  "network": "deny"
}
```
The worker resolves the adapter from an allowlist, validates the manifest, verifies the toolchain, runs with structured arguments, enforces resource limits, collects logs and outputs, and returns a signed evidence envelope. Arbitrary user-supplied shell commands are not part of this contract.

## Preview and player environment
- Browser preview uses an isolated origin or static preview server, restrictive CSP, no ambient filesystem access and no secrets.
- Native preview runs in a separate process/container/VM appropriate to the host OS.
- Game saves are separate from EKTA's canonical knowledge graph; importing a save requires a versioned schema and explicit user action.
- Input abstraction maps keyboard, pointer/touch and gamepad to semantic actions.
- Audio is opt-in after user gesture where browser policy requires it; mute and volume controls are mandatory for release.
- Window lifecycle, focus loss, suspend/resume and device rotation must be tested per target.

## Offline provisioning plan
1. Select engine and exact version; avoid installing all engines.
2. Check OS, CPU architecture, RAM, GPU/API, disk space and target export requirements.
3. Record official source, license, archive size, SHA-256 and signature where available.
4. Download into a staging cache; verify checksum/signature before extraction.
5. Extract with archive path traversal and symlink protections.
6. Install export templates/SDKs only for selected targets.
7. Run a minimal sample build offline.
8. Store package metadata and toolchain manifest; keep binary caches out of Git unless explicitly approved.
9. Repeat on a clean environment to establish reproducibility.

## Resource profiles
Do not guess hardware capacity. Each toolchain profile must declare minimum/recommended RAM, CPU architecture, GPU/API, disk and export dependencies from official requirements and a measured local probe. Unknown hardware remains UNKNOWN rather than inferred.

## Security boundary
No arbitrary plugin execution, build scripts, shaders or game binaries in the EKTA UI process. Native workers must be isolated and disposable. Secrets/signing credentials are injected only at release time through protected secret storage and never serialized into logs or artifacts.
