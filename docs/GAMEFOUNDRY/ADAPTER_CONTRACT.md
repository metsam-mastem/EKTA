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
  "capabilities": ["2d", "input", "web-static-package"],
  "targets": ["web"],
  "operations": ["validate", "inspect", "package"],
  "network": "deny",
  "execution_mode": "static-only",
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

Implemented Browser Canvas operations:
- `validate`: static manifest and entry-point validation through `ekta_runtime.game_project`.
- `inspect`: checks adapter identity, web target and HTML entry point; does not execute content.
- `package`: creates a deterministic ZIP of project files, with file-count/size bounds and symlink rejection.

Preview remains opening the sample HTML in a browser by an explicit user action. The adapter does not launch a browser or execute project code. Build, automated runtime tests and profiling are not implemented.

## Result envelope
Every operation should return schema version, job ID, adapter/version, status, timestamps, input hash, output hashes, exit status, bounded logs, warnings and evidence references. Current static commands return a reduced JSON report; a shared job/evidence envelope remains a platform integration task. Failure must not erase inputs or prior successful artifacts.

## Security
- Use argument arrays, never shell interpolation.
- Resolve binaries only from approved installation manifests.
- Confine working and output directories.
- Set CPU, memory, process, disk and wall-clock limits for future execution adapters.
- Deny network by default; pin and audit any exception.
- Do not expose host secrets to project code.
- Treat plugins, scripts, shaders, archives and assets as untrusted.
- Never run untrusted game code inside the EKTA control-plane process.
- Static packaging rejects symlinks, caps file count and byte sizes, and writes outside the project root.

## Current support matrix
| Adapter | State | Notes |
|---|---|---|
| browser-canvas | STATIC PACKAGE IMPLEMENTED | Validate, inspect and deterministic static ZIP packaging; no code execution |
| Phaser | CATALOGED | Adapter/build not implemented |
| Godot | CATALOGED | PATH discovery only; build/run not implemented |
| Unity / Unreal / others | CATALOGED | No native adapter claim |

## Acceptance
An adapter is not BUILD_VERIFIED until a pinned toolchain builds a deterministic sample on a declared runner. It is not RUNTIME_VERIFIED until the output launches and passes target-specific smoke tests.
