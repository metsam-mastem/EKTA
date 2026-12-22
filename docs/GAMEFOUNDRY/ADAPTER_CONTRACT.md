# GameFoundry Adapter Contract
**ID:** EKTA-GAMEFOUNDRY-ADAPTER-0001 · **Schema:** 1.0

## Purpose
An adapter bridges one engine's native project/build/runtime behavior to shared EKTA project, artifact and evidence services. Adapters are versioned, isolated and optional. Native project files remain authoritative.

## Required descriptor
```json
{
  "schema_version": "1.0",
  "adapter_id": "browser-canvas",
  "adapter_version": "1.0.0",
  "engine": {"name": "Browser Canvas", "version": "native-browser"},
  "capabilities": ["2d", "input", "audio-optional", "web-preview"],
  "targets": ["web"],
  "operations": ["validate", "preview"],
  "network": "deny",
  "execution_mode": "browser-sandbox",
  "project_manifest": "game.project.json",
  "health_check": {"type": "static-contract"},
  "license": "project-defined"
}
```

## Lifecycle API
Adapters should implement these logical operations:
- `validate(project, policy) -> ValidationReport`
- `inspect(project) -> ProjectInfo`
- `build(project, target, profile) -> BuildResult`
- `preview(artifact, target) -> PreviewHandle`
- `test(project, suite) -> TestReport`
- `profile(artifact, scenario) -> ProfileReport`
- `package(artifact, release_profile) -> DeliveryBundle`

The current browser starter supports direct preview as static files. The Python doctor is discovery-only. Native build and process-launch operations are not yet enabled.

## Result envelope
Every operation returns schema version, job ID, adapter/version, status, timestamps, input hash, output hashes, exit status, bounded logs, warnings, and evidence references. Failure must not erase inputs or prior successful artifacts.

## Security
- Use argument arrays, never shell interpolation.
- Resolve binaries only from approved installation manifests.
- Confine working and output directories.
- Set CPU, memory, process, disk and wall-clock limits.
- Deny network by default; pin and audit any exception.
- Do not expose host secrets to project code.
- Treat plugins, scripts, shaders, archives and assets as untrusted.
- Never run untrusted game code inside the EKTA control-plane process.

## Current support matrix
| Adapter | State | Notes |
|---|---|---|
| browser-canvas | SAMPLE AVAILABLE | Offline static preview, no external dependency |
| Phaser | CATALOGED | Adapter/build not implemented |
| Godot | CATALOGED | PATH discovery only; build/run not implemented |
| Unity / Unreal / others | CATALOGED | No native adapter claim |

## Acceptance
An adapter is not BUILD_VERIFIED until a pinned toolchain builds a deterministic sample on a declared runner. It is not RUNTIME_VERIFIED until the output launches and passes target-specific smoke tests.
