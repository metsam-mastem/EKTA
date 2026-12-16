# EMEW Android Engineering Workstation

Native Android application project for the EMEW product.

Canonical product specification: [docs/EMEW/README.md](../../docs/EMEW/README.md)  
Architecture: [docs/EMEW/ARCHITECTURE.md](../../docs/EMEW/ARCHITECTURE.md)  
UI/UX system: [docs/EMEW/UI_UX_SPECIFICATION.md](../../docs/EMEW/UI_UX_SPECIFICATION.md)  
Source acquisition: [docs/EMEW/SOURCE_ACQUISITION_PLAN.md](../../docs/EMEW/SOURCE_ACQUISITION_PLAN.md)  
JAF project manifest: [forge.project.json](forge.project.json)

## Implemented in this branch

- Standalone Android Gradle project using Kotlin and Jetpack Compose.
- PTP-01 light/dark color schemes.
- Five-destination adaptive navigation (bottom bar on compact widths; navigation rail at 600 dp and wider).
- Home dashboard with quick-action routes and explicit capability/status labels.
- Initial Terminal, Workspaces, Intelligence and Documentation screens. These are UI shells; no process, Git, MCP or RAG backend is connected.
- English and Persian Android string resources. The app follows the device locale; Persian resources use Android RTL layout direction.
- JAF-compatible project manifest.
- Unit test for primary navigation contract.
- GitHub Actions workflow to assemble a debug APK, run JVM unit tests and compile instrumentation-test sources.

## Build baseline

| Component | Pinned version |
|---|---:|
| Android Gradle Plugin | 9.5.0 |
| Gradle | 9.6.0 |
| Kotlin | 2.4.10 |
| Compose BOM | 2026.12.00 |
| Android compile SDK / target SDK | 37.1 / 36 |
| Minimum SDK | 26 |
| Java toolchain | 17 |

The Gradle executable is provisioned explicitly by CI. A Gradle Wrapper JAR/scripts have not been committed in this slice; wrapper generation and verification remain follow-up work.

## Explicit non-claims

- No APK build or device installation is claimed until CI/device evidence exists.
- Terminal is not executable: PTY, process broker, runtime adapters and command approval are not connected.
- No Python/Node/Rust/Go runtime, compiler, SDK or IDE is bundled.
- File access, SAF, Git, MCP, RAG, knowledge graph, package acquisition and overlays are not implemented.
- No privileged access, Shizuku or root integration is enabled.
- No third-party source repository or binary is vendored.

## JAF boundary

The project manifest conforms to schemas/android-forge-project.schema.json. JAF remains the shared project manifest, engine registry and future build-orchestration authority. This Android project does not introduce a second engine registry or a replacement build broker.

## Next implementation gates

1. Obtain green Android CI and resolve every compiler/test issue.
2. Add instrumented navigation and localization verification on an emulator.
3. Implement app-private workspace storage and SAF document selection.
4. Define and test PTY/process-broker contracts before integrating a terminal backend.
5. Evaluate Python runtime choices on ARM64 with package, ABI, licensing and storage evidence.
6. Implement runtime/package registries and signed, checksum-verified artifact intake.