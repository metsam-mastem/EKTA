# EMEW Implementation Status

**Document ID:** EMEW-STATUS-001  
**Baseline:** 0.2.0-dev  
**Updated:** 2026-12-16  
**Branch:** `feat/emew-android-workstation-foundation`

## Status semantics

- **PASS:** an observable test or check passed for the referenced revision.
- **FAIL:** an observable check failed and remains unresolved.
- **IN PROGRESS:** execution is currently running.
- **NOT RUN:** no execution evidence exists.
- **BLOCKED:** a prerequisite or permission is unavailable.

## Implemented local capabilities

| Capability | State | Implementation | Remaining acceptance gate |
|---|---|---|---|
| Native Compose shell | PASS (historical build) | Kotlin, Compose, adaptive navigation, PTP-01 | Re-run build after local-core changes |
| Persian / English resources | IMPLEMENTED | Android resource qualifiers | Emulator RTL and localization checks |
| Private workspace create/list | IMPLEMENTED | App-private storage, validated names, path boundary check | Unit + instrumentation tests |
| Device command console | IMPLEMENTED | Read-only allowlist, token validation, timeout, output cap | Emulator execution test; PTY is separate |
| SAF folder selection | IMPLEMENTED | Persistable user grant and child listing | Device provider compatibility test |
| Runtime inspector | IMPLEMENTED | Android/API, ABI, CPU, heap and memory snapshot | Device validation |
| Dependency lock state | IMPLEMENTED | Strict Gradle lock mode and committed lockfile | CI verification gate |
| Dependency integrity | IMPLEMENTED | SHA-256 verification metadata and wrapper checksums | CI verification gate |
| OSV vulnerability scan | IN PROGRESS | Pinned OSV-Scanner CLI in preflight | Complete scan and review findings |
| SPDX SBOM | IN PROGRESS | OSV-Scanner SPDX 2.3 output | Validate artifact generation |
| License inventory | IN PROGRESS | OSV-Scanner license report | Review all detected licenses |
| Android Lint / JVM tests | IN PROGRESS | Gradle preflight | Resolve findings |
| Emulator instrumentation | NOT RUN | Connected Android test job | Execute navigation, workspace and command tests |
| Gated debug APK | NOT RUN | Manual workflow dispatch only | Run only after preflight and emulator pass |

## Not implemented

| Capability | State | Required implementation boundary |
|---|---|---|
| Full interactive terminal / PTY | NOT RUN | PTY backend, session lifecycle, resize, stdin, signals, scrollback |
| General process broker | NOT RUN | Structured argv, executable policy, approvals, quotas, cancellation, audit |
| File create/read/write/rename/delete | NOT RUN | SAF document operations, safe overwrite and transactional behavior |
| Git workbench | NOT RUN | Repository adapter, credential vault, status/diff/commit/push policy |
| Python runtime | NOT RUN | ARM64 runtime evaluation, package ABI matrix, licensing, storage and offline install |
| Node.js / Rust / Go / C-C++ runtimes | NOT RUN | Versioned runtime adapters and verified artifact acquisition |
| Compiler / SDK / IDE manager | NOT RUN | Metadata registry, resolver, artifact store, integrity and rollback |
| MCP gateway | NOT RUN | Protocol negotiation, transport adapters, capability grants and audit |
| RAG / vector search | NOT RUN | Ingestion pipeline, source spans, embeddings, vector index and provenance |
| Knowledge graph | NOT RUN | EKTA typed schema projections and graph query service |
| Agent engine | NOT RUN | Planner, tool policy, task state, approval and evidence ledger |
| Documentation / code catalog | NOT RUN | Offline index, search, versioned source references and import pipeline |
| Shizuku / ADB integration | NOT RUN | User-controlled capability adapter and device-specific tests |
| Overlay / floating controls | NOT RUN | Explicit Android permission and lifecycle-safe service |
| Root adapter | NOT RUN | Disabled-by-default, operation-scoped high-risk capability |
| Release signing / publication | BLOCKED | Separate signing design, secret setup and explicit approval |
| Xiaomi / HyperOS device validation | NOT RUN | Physical target-device test session |

## Execution order

1. Close CI preflight: dependency verification, OSV, SPDX, license inventory, lint and JVM tests.
2. Close Android Emulator instrumentation tests.
3. Fix all compile, lint and test deviations; rerun the complete gate.
4. Implement full SAF document operations and workspace lifecycle.
5. Define and test PTY and process-broker contracts before integrating an interactive shell.
6. Build runtime catalog and one ARM64 runtime spike; Python is the first candidate after license and footprint review.
7. Add Git adapter and credential handling.
8. Add MCP gateway, then RAG and graph projections.
9. Add agent orchestration only after the capability broker and audit ledger are stable.
10. Validate on the target Xiaomi/HyperOS device.
11. Produce a debug APK through the manual gate; production signing remains a separate approved release process.

## Evidence references

- Product and scope: `docs/EMEW/PRODUCT_REQUIREMENTS.md`
- Architecture: `docs/EMEW/ARCHITECTURE.md`
- Build pipeline: `docs/EMEW/BUILD_PIPELINE.md`
- Source governance: `docs/EMEW/SOURCE_ACQUISITION_PLAN.md`
- Workflow: `.github/workflows/emew-android.yml`
