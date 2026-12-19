# EMEW Source and Artifact Acquisition Plan

**Document ID:** EKTA-EMEW-SOURCE-0001  
**Version:** 0.1.0  
**Status:** PROPOSED / DISCOVERY BASELINE

## 1. Objective

Build a reproducible, offline-capable catalog of useful runtimes, libraries, frameworks, compilers, SDKs, IDE components, language servers, package managers, MCP servers, agents, documentation and examples for EMEW.

The objective is not to copy every repository into EKTA or to place all binaries inside the APK. That would create unbounded storage, licensing, security, ABI, update and maintenance risk.

## 2. Acquisition policy

Use EKTA's canonical policy in `SOURCE/POLICY/ARTIFACT_ACQUISITION.md` and `SOURCE/README.md`. Supported acquisition modes:
- METADATA_ONLY
- GIT_REFERENCE
- SOURCE_VENDOR
- RELEASE_ARTIFACT
- LOCAL_CACHE
- ADAPTER

Default to METADATA_ONLY during discovery. Promote to GIT_REFERENCE or SOURCE_VENDOR only after exact revision, license, notices, security and compatibility checks. Use RELEASE_ARTIFACT or LOCAL_CACHE for large SDKs, compilers, models and datasets.

## 3. Why bulk vendoring is rejected

- A repository may contain submodules, generated files, test fixtures and binaries with different terms.
- Code, documentation, model weights, datasets and fonts may have different licenses.
- Compiler and SDK archives can be multiple gigabytes and are architecture/OS-specific.
- Vendoring creates update and vulnerability obligations.
- Copying a source tree does not provide a runnable Android-compatible binary.
- Git history is not an artifact store; large binaries and caches must remain outside ordinary Git.

## 4. Candidate source families

The initial source register is a discovery queue, not an approved dependency lockfile.

| Family | Candidate | Intended role | Initial acquisition |
|---|---|---|---|
| Android UI | AndroidX / Jetpack Compose / Material 3 | Native UI and adaptive components | Maven dependency, pinned BOM |
| Android storage | AndroidX DocumentFile / SAF | URI-based document access | Maven dependency |
| Android jobs | AndroidX WorkManager | Deferrable background work | Maven dependency |
| Python | Chaquopy or embedded CPython | Python runtime adapter | License/size/ABI evaluation first |
| Python alternative | CPython Android build | Embedded interpreter | Pinned build/release artifact |
| Terminal | Termux terminal-view / terminal-emulator | Terminal rendering reference/component candidate | Inspect component license and API; do not copy GPL app wholesale |
| Terminal alternative | libvterm | Terminal protocol/emulation core candidate | License, JNI and Android ABI review |
| MCP | Official Kotlin MCP SDK | MCP client/server protocol adapter | Pin artifact and inspect mixed license history |
| Vector | SQLite-Vector | Local vector search candidate | Apache-2.0 reported upstream; validate ARM64 Android build and extension loading |
| Inference | ONNX Runtime | Local embedding/inference provider | Official Android AAR / native package |
| Language parsing | tree-sitter | Syntax parsing and highlighting | Pin grammar/runtime licenses individually |
| Language services | LSP4J / language servers | Completion, diagnostics and navigation | Per-server runtime and license review |
| Native compiler | Android NDK / Clang | C/C++ toolchain | Official SDK package; external managed cache |
| Rust | Rust toolchain + cargo-ndk | Rust Android target build | Official toolchain and pinned target components |
| Java/Kotlin | JDK / Kotlin compiler / Gradle | JVM and Android builds | Version matrix; managed external SDK cache |
| Git | JGit or libgit2 | Repository operations | Select after license and Android compatibility review |
| Device bridge | Shizuku API | Optional privileged-operation bridge | Permission and operation review |
| Local data | SQLite / FTS5 / Room | Metadata, search and state | Android platform / Maven dependencies |

## 5. Required source record

Every candidate must include:
- canonical source ID;
- upstream repository and documentation URL;
- exact release/tag/commit;
- code license and license URL;
- docs license;
- model/data/font/license fields when applicable;
- copyright and NOTICE files;
- dependency and submodule inventory;
- supported Android API and ABI;
- artifact filename, byte size and SHA-256;
- security advisory and maintenance review;
- install footprint and runtime requirements;
- acquisition mode and local storage path;
- test evidence and reviewer decision.

## 6. Download and import workflow

1. Discover upstream source and official documentation.
2. Confirm project identity and repository ownership.
3. Inspect root license, nested licenses, notices, submodules and asset terms.
4. Pin an immutable release tag or commit.
5. Select the smallest required component; do not import the entire repository by default.
6. Download directly from the official upstream release/archive or use a pinned Git submodule.
7. Verify SHA-256 and upstream signatures/checksums.
8. Inspect archive paths, symlinks, executable payloads and secrets.
9. Run static/security review without executing install hooks.
10. Validate build compatibility for Android API 36 / ARM64 where relevant.
11. Add source record, attribution, license files and SBOM entry.
12. Run tests and device validation before marking VERIFIED or INTEGRATED.

## 7. Storage allocation

- Git: specifications, small adapters, manifests, license notices, source references and tests.
- Git submodule: selected upstream source when its license and maintenance model justify it.
- Git LFS / external object store: large source snapshots or binary artifacts where policy permits.
- Device artifact cache: downloaded SDKs, compilers, runtime packs and model files.
- User-controlled offline bundle: complete pinned dependency closure and manifest.
- Never commit secrets, signing keys, personal files or unreviewed third-party artifacts.

## 8. Initial priority

P0: AndroidX Compose, Kotlin/Gradle baseline, Android SAF, process/PTY feasibility, Python ARM64 packaging, Git read-only inspection, license/provenance pipeline.

P1: Node.js/JavaScript runtime, MCP Kotlin SDK, SQLite/FTS, vector extension, ONNX Runtime, tree-sitter, language-server adapter.

P2: Rust/Go toolchains, additional JVM/.NET/R/Julia runtimes, remote workers, additional compilers and IDE integrations.

P3: broad ecosystem catalog, curated offline documentation bundles, optional marketplace and user-submitted packages.

## 9. Current evidence

The upstream sources listed here are candidates only. Except where a primary source explicitly confirms a license or capability, the record remains REVIEW_REQUIRED. No source archive or binary is claimed as downloaded, vendored, hash-verified, built or tested by this document.
