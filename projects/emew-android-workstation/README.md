# EMEW Android Engineering Workstation

This directory is reserved for the native Android application implementation.

Canonical product specification: [docs/EMEW/README.md](../../docs/EMEW/README.md)  
Architecture: [docs/EMEW/ARCHITECTURE.md](../../docs/EMEW/ARCHITECTURE.md)  
UI/UX system: [docs/EMEW/UI_UX_SPECIFICATION.md](../../docs/EMEW/UI_UX_SPECIFICATION.md)  
Source acquisition: [docs/EMEW/SOURCE_ACQUISITION_PLAN.md](../../docs/EMEW/SOURCE_ACQUISITION_PLAN.md)

## Implementation state

**NOT IMPLEMENTED.** This directory currently contains only the implementation entry point. No Gradle project, Kotlin source, APK, runtime package, SDK bundle or vendored third-party source is included yet.

The implementation must use JARYAN Android Forge (JAF) as the project-generation/build subsystem where applicable, rather than duplicating its engine orchestration. The first code change must inspect JAF's current project manifest, adapter contracts and tests, then add a dedicated EMEW application template or project using the established contracts.

## Required first implementation slice

1. Kotlin + Jetpack Compose Android application shell.
2. PTP-01 color tokens and accessible light/dark theme.
3. Adaptive navigation and Home dashboard.
4. Terminal screen shell with a tested PTY adapter boundary.
5. App-private file browser plus SAF picker.
6. Runtime and package catalog with truthful install states.
7. Unit/UI tests and CI build evidence.
