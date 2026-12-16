# EMEW Android Engineering Workstation

Native Android application project for the EMEW product.

Canonical product specification: [docs/EMEW/README.md](../../docs/EMEW/README.md)  
Architecture: [docs/EMEW/ARCHITECTURE.md](../../docs/EMEW/ARCHITECTURE.md)  
UI/UX system: [docs/EMEW/UI_UX_SPECIFICATION.md](../../docs/EMEW/UI_UX_SPECIFICATION.md)  
Build and CI/CD pipeline: [docs/EMEW/BUILD_PIPELINE.md](../../docs/EMEW/BUILD_PIPELINE.md)  
Source acquisition: [docs/EMEW/SOURCE_ACQUISITION_PLAN.md](../../docs/EMEW/SOURCE_ACQUISITION_PLAN.md)  
JAF project manifest: [forge.project.json](forge.project.json)

## Implemented

- Native Android Gradle project using Kotlin and Jetpack Compose.
- PTP-01 light/dark color schemes and adaptive navigation.
- Dashboard plus initial Terminal, Workspaces, Intelligence and Library screens.
- Persian and English Android string resources.
- JAF-compatible project manifest.
- Gradle Wrapper 9.6.0 with the official distribution SHA-256 pinned.
- Dependency locking enabled for every configuration.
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

The current UI is a foundation, not a finished all-in-one workstation. Terminal PTY, process broker, runtime adapters, SAF file operations, Git, MCP, RAG, knowledge graph, package acquisition, Shizuku and overlay controls are separate implementation gates. Do not infer these capabilities from navigation labels.

No release-signed APK is produced. Debug packaging is opt-in and gated; release signing requires a separately approved signing design and secret configuration.
