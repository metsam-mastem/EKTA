# JARYAN Android Forge — Engine Adapter Contract

**Contract ID:** EKTA-CONTRACT-JAF-ENGINE-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Purpose

Define the boundary between the engine-neutral orchestrator and framework-specific tooling. An engine adapter is a locally installed, versioned integration. It is not a free-form command prompt.

## 2. Required adapter descriptor

Each adapter must publish a descriptor equivalent to:

```json
{
  "adapter_api_version": "1.0",
  "engine_id": "android-native",
  "display_name": "Android Native (Kotlin + Gradle)",
  "framework_version": "declared-at-runtime",
  "supported_project_kinds": ["android-app"],
  "capabilities": {
    "scaffold": true,
    "validate": true,
    "build_debug": true,
    "build_release": false,
    "test_unit": true,
    "test_instrumented": false,
    "install": false,
    "export_source": true
  },
  "requirements": [
    {"tool": "java", "minimum_version": "declared-by-adapter"},
    {"tool": "android-sdk", "minimum_version": "declared-by-adapter"},
    {"tool": "gradle-wrapper", "minimum_version": "project-pinned"}
  ],
  "artifact_kinds": ["apk", "source-zip"],
  "status": "NOT_IMPLEMENTED"
}
```

This is an illustrative descriptor. Actual version constraints must be pinned and validated against official framework documentation when the adapter is implemented.

## 3. Required operations

| Operation | Input | Output | Safety |
|---|---|---|---|
| `describe()` | none | descriptor and compatibility | read-only |
| `doctor()` | host environment | prerequisite report | read-only |
| `scaffold()` | validated manifest, template revision, destination | file plan and result | preview before writes |
| `validate()` | project path | structured diagnostics | read-only |
| `build_debug()` | project path, build profile | exit code, logs, artifacts | approval required before execution |
| `test()` | project path, test profile | test report and exit code | approval required before execution |
| `package()` | build record, artifact policy | package metadata and hashes | no implicit signing |
| `export_source()` | project path, export policy | archive and manifest | exclude secrets/caches |

Release build, signing, device installation and publishing are separate privileged capabilities. They must not be inferred from debug build support.

## 4. Process execution requirements

- Execute a fixed executable with an argument vector.
- Set an explicit working directory constrained to the project root.
- Never concatenate user text into a shell command.
- Set a timeout and support cancellation.
- Capture stdout, stderr, exit code and start/end timestamps.
- Redact configured secrets before persistence.
- Reject path traversal and symlinks escaping the workspace.
- Require explicit user approval before invoking build/test/install/sign operations.
- Return structured errors; never convert a non-zero exit code into success.

## 5. Capability negotiation

The orchestrator computes effective capabilities as the intersection of:
1. Adapter-declared capabilities.
2. Host toolchain readiness.
3. Project manifest requirements.
4. User policy and approvals.

Example: an adapter may support Flutter builds, but if Flutter SDK or Android SDK is missing, the effective `build_debug` capability is `BLOCKED`, not PASS.

## 6. Compatibility and versioning

- Adapter API uses semantic versioning.
- Breaking contract changes require a major version.
- New optional capabilities are minor additions.
- Bug fixes that preserve behavior are patch changes.
- Adapters must reject unsupported manifest schema or adapter API versions explicitly.
- Every build record captures adapter version and framework/toolchain versions.

## 7. Conformance tests

An adapter is not marked `VERIFIED` until it passes:
- Descriptor schema validation.
- Missing-tool and incompatible-version detection.
- Scaffold path containment tests.
- Deterministic output/manifest tests.
- Non-zero process exit propagation.
- Timeout and cancellation behavior.
- Log redaction tests.
- Artifact discovery and checksum tests.
- A minimal real build on a documented host.

Until those tests are implemented and executed, conformance is `NOT RUN`.
