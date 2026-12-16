# EMEW Android Engineering Workstation

Native Android application project for the EMEW product.

Canonical product specification: [docs/EMEW/README.md](../../docs/EMEW/README.md)  
Architecture: [docs/EMEW/ARCHITECTURE.md](../../docs/EMEW/ARCHITECTURE.md)  
UI/UX system: [docs/EMEW/UI_UX_SPECIFICATION.md](../../docs/EMEW/UI_UX_SPECIFICATION.md)  
Build and CI/CD pipeline: [docs/EMEW/BUILD_PIPELINE.md](../../docs/EMEW/BUILD_PIPELINE.md)  
Implementation status: [docs/EMEW/IMPLEMENTATION_STATUS.md](../../docs/EMEW/IMPLEMENTATION_STATUS.md)  
Source acquisition: [docs/EMEW/SOURCE_ACQUISITION_PLAN.md](../../docs/EMEW/SOURCE_ACQUISITION_PLAN.md)  
JAF project manifest: [forge.project.json](forge.project.json)

## Implemented

- Native Android Gradle project using Kotlin and Jetpack Compose.
- PTP-01 light/dark color schemes and adaptive navigation.
- Dashboard plus Terminal, Workspaces, Runtime and Library screens.
- App-private workspace creation/listing with path traversal and name validation.
- Read-only device command runner with a strict command allowlist, shell-operator rejection, timeout and output cap; this is not a PTY shell.
- Android Storage Access Framework folder selection, persisted permission and immediate child listing; no broad storage permission.
- Runtime inspector for Android/API version, ABIs, CPU cores, app heap and device memory.
- Persian and English Android string resources.
- Unit tests for command policy and workspace name/path policy.
- Instrumentation smoke tests for command execution and workspace creation.
- JAF-compatible project manifest.
- Gradle Wrapper 9.6.0 with the official distribution SHA-256 pinned.
- Strict Gradle dependency locking enabled for every configuration, with committed `app/gradle.lockfile` and `gradle/verification-metadata.xml` SHA-256 checksums.
- Gradle configuration cache and build cache enabled.
- Multi-stage GitHub Actions pipeline with SDK provisioning, wrapper verification, dependency locking, SHA-256 verification metadata, OSV vulnerability scanning, SPDX SBOM generation, license inventory, lint, JVM tests and emulator instrumentation tests.
- Debug APK packaging is a separate manual gate and runs only after preflight and emulator tests pass.

## Pinned build baseline

| Component | Version |
|---|---:|
| Android Gradle Plugin | 9.5.0 |
| Gradle Wrapper | 9.6.0 |
| Kotlin Compose plugin | 2.4.10 |
| Compose BOM | 2026.12.00 |
| Android compile SDK | 37.1 |
| Android target SDK | 36 |
| Minimum SDK | 26 |
| Java toolchain | 17 |

CI workflow: `.github/workflows/emew-android.yml`. The workflow runs preparation and test gates first; debug APK packaging requires an explicit manual dispatch with `build_debug_apk=true`.

## Capability status

The local core is now functional but intentionally bounded. Full PTY sessions, a general process broker, Git operations, MCP, RAG, knowledge graph, package/runtime installation, Shizuku, overlays and root integration are not implemented. SAF currently selects and lists a granted folder; full file editing, copy/move and deletion are pending. Do not infer capabilities from navigation labels.

No release-signed APK is produced. Debug packaging is opt-in and gated; release signing requires a separately approved signing design and secret configuration.
