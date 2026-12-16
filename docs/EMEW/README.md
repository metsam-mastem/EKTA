# EMEW — Android Engineering Workstation

**Product ID:** EMEW  
**Version:** 0.1.0  
**Status:** LOCAL CORE IMPLEMENTED — BUILD AND DEVICE VALIDATION PENDING  
**Repository:** EKTA  
**Target:** Android 16+, ARM64 first; Redmi Note 13 Pro 5G is the initial compatibility target  
**Execution posture:** Local-first, offline-capable, hybrid by explicit policy

## 1. Product definition

EMEW is a native Android engineering workstation that combines a professional terminal/CLI, multi-runtime execution, source and package management, code editing, Git, MCP, RAG, knowledge navigation, automation, device integration and evidence-based administration in one modular application.

EMEW is not a Termux skin, a Linux distribution, an unrestricted root manager, or a bundle that blindly copies every upstream repository. Its control plane is Android-native. Execution capabilities are provided by replaceable, versioned adapters and bounded local or remote workers.

## 2. Relationship to existing EKTA systems

- **JARYAN Android Forge (JAF)** remains EKTA's Android application project factory and multi-engine build subsystem. EMEW is a separate end-user Android application product.
- JAF may be used to scaffold, build, test and package EMEW; EMEW must not duplicate JAF's project-generation or build orchestration logic.
- EMEW reuses EKTA's existing runtime modes, execution broker, capability policy, evidence/provenance, SOURCE intake, plugin orchestration, agent registry, knowledge schemas and canonical Git records.
- EMEW must not create parallel canonical registries for plugins, agents, sources, concepts or execution policy. It may maintain device-local projections and caches that reference EKTA canonical IDs and revisions.

## 3. Product principles

1. Native Android control plane; no dependency on Termux as the primary engine.
2. Runtime adapters are independent, versioned and capability-declared.
3. Local-first behavior; network access and remote execution are explicit.
4. A package is not executable merely because it is listed or downloaded.
5. Every acquired artifact has provenance, pinned version, license, checksum and compatibility evidence.
6. Keep the APK bootstrap small; install optional runtimes and toolchains as separately managed packages.
7. Preserve upstream licenses and notices; do not vendor unreviewed repositories.
8. Device access follows Android permission boundaries and fails closed.
9. UI is Persian-inspired, minimal, accessible, adaptive and native to Android.
10. No PASS claim without a reproducible test or CI result.

## 4. Product spaces

- Overview dashboard
- Terminal and command palette
- Runtime and process manager
- Package, framework, SDK and compiler center
- Code editor and language services
- Git workbench
- File commander and storage access
- MCP and tool gateway
- Agent and automation center
- RAG, search and knowledge graph
- Documentation and learning library
- Device integration and permission center
- Administration, audit and diagnostics

## 5. Initial vertical slice

The first executable slice must prove one complete, useful path:
- Android-native application shell using Kotlin and Jetpack Compose.
- Persian technical design tokens and light/dark themes.
- Dashboard navigation and responsive panels.
- Terminal session UI with a clearly declared backend boundary.
- Local file browsing through app-private storage and Storage Access Framework.
- Python execution adapter proof-of-concept, with explicit package/runtime availability state.
- Process/job lifecycle and structured logs.
- Git status and read-only repository inspection.
- No unrestricted shell, root action, background daemon or release signing in the first slice.

## 6. Non-goals and constraints

- "All languages" is a catalog and adapter roadmap, not a promise that every language can run natively on every Android device.
- Linux distributions, desktop IDEs, compilers and SDKs may require a compatible remote worker or a separately installed userspace.
- Android app sandboxing, scoped storage, background execution limits and OEM policies remain in force.
- Root, Shizuku and ADB are optional adapters, not prerequisites for ordinary operation.
- Large SDKs, source trees, model weights and datasets do not belong in ordinary Git history.
- No third-party project is copied until exact code, documentation, model and data licenses have been reviewed independently.

## 7. Research and acquisition

- [Research register](RESEARCH_REGISTER.md) records primary platform, runtime, terminal, MCP, vector and device-integration sources.
- [Source acquisition plan](SOURCE_ACQUISITION_PLAN.md), [source register](SOURCE_REGISTER.csv), [intake checklist](ACQUISITION_CHECKLIST.md) and [upstream reuse matrix](UPSTREAM_REUSE_MATRIX.md) govern exact upstream imports.
- [UI/UX specification](UI_UX_SPECIFICATION.md) and [machine-readable design tokens](../../projects/emew-android-workstation/design/design-tokens.json) define the initial visual system.
- [Upstream reuse matrix](UPSTREAM_REUSE_MATRIX.md) and [delivery orchestration plan](ORCHESTRATION_PLAN.md) define the reuse candidates, parallel work lanes and acceptance gates.

## 8. Status vocabulary

Use EKTA's evidence states: PROPOSED, RESEARCHED, VERIFIED, IMPLEMENTED, VALIDATED, NOT_RUN, BLOCKED and DEPRECATED. This document establishes design intent only; it does not assert that an APK or runtime has been built.
