# UAPGE — Project Charter

**Document ID:** EKTA-PROJ-UAPGE-0001  
**Version:** 0.1.0  
**Status:** PROPOSED FOUNDATION

## 1. Purpose

Define a reusable local-first application generation and packaging pipeline that accepts supported source projects and produces platform-specific build or distribution artifacts through explicit, replaceable adapters.

## 2. Problem statement

Application delivery currently requires separate tooling for project inspection, dependency compatibility, source composition, platform builds, packaging, installers, checksums, signing and release evidence. UAPGE standardizes the cross-platform control flow without pretending that one compiler can translate arbitrary source code into every target format.

## 3. Target inputs

- Source directory or single-file web project.
- ZIP and other explicitly supported archive formats.
- Git worktree or repository checkout.
- Recognized project manifests and framework-specific project roots.
- Versioned UAPGE packs containing templates, modules, assets, runtime requirements or installer definitions.

Unknown, malformed, unsafe or unsupported inputs must be reported without execution.

## 4. Target outputs

- Web/HTML distribution.
- PWA distribution.
- Android APK through the Android-specific adapter.
- Windows EXE through a compatible Windows build adapter.
- ZIP source/distribution bundle.
- Portable application bundle where the target platform and application permit it.
- Installer packages through platform-specific installer adapters.

A target is available only when the selected adapter declares support, the host toolchain is ready, the project is compatible, and policy permits the requested operation.

## 5. Operating configuration

| Dimension | Baseline |
|---|---|
| Execution model | Local-first |
| Source handling | Inspect before extraction or execution |
| Build execution | Explicitly approved, bounded local process |
| Network | Disabled by default; dependency resolution requires a separate explicit policy |
| Installer generation | Platform-specific adapters |
| Signing | Separate privileged operation; credentials never stored in Git or manifests |
| Publishing | Out of scope for 0.1 |
| External workers | Future optional capability; disabled by default |

## 6. Non-goals

- Universal source-to-source translation.
- Guaranteed compilation of every language or framework to every platform.
- Automatic installation of SDKs, dependencies or applications.
- Arbitrary project-script execution during inspection.
- Silent signing, device installation, publishing or paid service use.
- Replacing EKTA's shared runtime, taxonomy, evidence store, plugin orchestration or CI.
- Replacing JARYAN Android Forge.

## 7. Success criteria for the foundation

1. Cross-platform project and pack contracts are versioned and schema-valid.
2. Build routes distinguish source recognition, compatibility, toolchain readiness and execution authorization.
3. Android responsibility is delegated to JAF without duplicating its runtime.
4. Output operations are non-destructive by default and path-contained.
5. Every build record can bind source revision, manifest hash, adapter/toolchain versions, command, exit code, logs, artifact hashes and test evidence.
6. Unsupported targets return BLOCKED with an actionable reason.
7. No implementation or validation status is promoted without exact evidence.

## 8. Governance

UAPGE is maintained within EKTA using additive, branch-based changes. Existing IDs, taxonomy values, JAF paths and runtime contracts remain unchanged. The repository license is undecided; no third-party source or asset may be redistributed until license and provenance review is complete.
