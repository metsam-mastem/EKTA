# EMEW Delivery Orchestration Plan

**Document ID:** EKTA-EMEW-ORCH-0001  
**Version:** 0.1.0  
**Status:** ACTIVE PLAN — orchestration plan is not execution evidence  
**PR:** #297  
**Branch:** `feat/emew-android-workstation-foundation`

## 1. Objective

Reduce implementation time by maximizing reuse of EKTA's existing engineering assets and verified upstream components while preserving independent project boundaries, reproducible builds, security controls and evidence quality.

## 2. Orchestration model

Use a dependency-aware work-package DAG. Work packages may be prepared in parallel when they do not mutate the same files or depend on an unresolved interface. Shared-file edits and GitHub writes are serialized. No autonomous agent execution is assumed: EKTA Agent Ecosystem and Plugin Orchestration currently provide descriptors and plan-only routing, not a general execution broker.

## 3. Work-package lanes

| Lane | Work package | Reused authority / upstream | Parallelism | Exit evidence |
|---|---|---|---|---|
| A | Build toolchain stabilization | JAF manifest, Gradle Wrapper, Android SDK, Gradle verification | Critical path | API 37.1 compile, dependency lock + checksums, lint and JVM tests |
| B | Source and license intake | EKTA SOURCE, source-record schema, artifact acquisition policy | Parallel with A | Exact commit, license/NOTICE inventory, hashes, ABI/API matrix |
| C | Git workbench | EKTA Git-native records; evaluate VibeSpace patterns and JGit/native Git options | Parallel research; implementation after interface review | Repo open/status/log/diff tests; credential isolation |
| D | PTY and terminal backend | TermFold first; compare Termux terminal libraries and Android-Terminal | Parallel research; code integration after license gate | PTY lifecycle, stream, resize, signal, cancellation and quota tests |
| E | Runtime provisioning | EKTA SOURCE artifact pipeline; TermFold PRoot packaging pattern | Parallel design | Reproducible ARM64 package acquisition, offline verification, safe extraction and rollback |
| F | Editor and language services | Existing EKTA Tree-sitter/LSP candidates; JCode/VibeSpace patterns | Parallel research | Large-file, parser, LSP, memory and cancellation benchmarks |
| G | Agent/MCP/RAG | EKTA Agent Ecosystem, Plugin Orchestration, Knowledge Intelligence, existing ICI MCP | Parallel contract mapping | Read-only first; explicit capability grants, audit, provenance and approval tests |
| H | Device adapters | Android permission model, existing Shizuku source candidate | Deferred until core is stable | Per-operation authorization, revocation and device/API tests |
| I | Release engineering | GitHub Actions, SBOM, OSV, attestations, JAF build contract | Critical path after A | CI gates pass; emulator tests pass; artifact checksum/attestation verified |

## 4. Dependency graph

```mermaid
flowchart TD
  A[ A: Build toolchain stabilization ] --> I[ I: Release engineering ]
  B[ B: Source and license intake ] --> C[ C: Git workbench ]
  B --> D[ D: PTY terminal backend ]
  B --> E[ E: Runtime provisioning ]
  B --> F[ F: Editor and language services ]
  C --> G[ G: Agent/MCP/RAG integration ]
  D --> E
  E --> I
  F --> I
  G --> I
  A --> I
  I --> H[ H: Device adapters and final device qualification ]
```

A and B start first. C–G are prepared as parallel design/integration lanes, but no source integration may bypass B's license and provenance gate. H remains deferred until the local core and security model are stable.

## 5. Immediate corrective queue

| Priority | Task | Reason | State |
|---:|---|---|---|
| P0 | Align compile SDK to API 37.1 in Gradle, JAF manifest and CI provisioning | CI dependency metadata bootstrap failed because Compose/AndroidX artifacts require API 37.1 | CHANGES COMMITTED; rerun evidence pending |
| P0 | Execute full provisioning job on latest PR head | The latest connector-triggered push run had no jobs; prior full run failed before tests/security due SDK mismatch | BLOCKED on a valid CI trigger |
| P0 | Refresh dependency lock and verification metadata | Generated metadata must reflect the exact resolved graph | NOT RUN on corrected API baseline |
| P0 | Run lint, JVM tests, OSV gate, SPDX and license inventory | No security or test PASS evidence exists for corrected head | NOT RUN |
| P1 | Audit upstream licenses and pin exact revisions | Candidate discovery is not approval to vendor | IN PROGRESS |
| P1 | Add Git and PTY adapters from reviewed implementations | Avoid custom reimplementation | NOT STARTED |
| P1 | Add runtime provisioning and offline bundle tests | Required for a useful local-first workstation | NOT STARTED |
| P2 | Integrate MCP/RAG/agents and device adapters | Depends on policy, broker and runtime boundaries | NOT STARTED |

## 6. CI/CD performance and correctness rules

1. Keep tool versions, action SHAs, Gradle distribution checksum, dependency locks and artifact checksums pinned.
2. Run independent static checks and dependency/security analysis in parallel once dependency resolution is stable.
3. Reuse Gradle caches between trusted branch runs; never let untrusted PR code write privileged caches or secrets.
4. Keep emulator tests in a separate job and run only after compile/lint/unit/security gates pass.
5. Upload test results, lint reports, OSV JSON, SPDX SBOM, license inventory and build metadata even on failure.
6. Build APK only after required gates pass; packaging remains manual until release criteria are met.
7. Keep signing keys and API credentials outside Git and CI logs.
8. Avoid a CI job that pushes generated lockfiles back into the same branch during the test run. Prefer a deterministic metadata-generation job and a reviewed update commit to prevent cancellation loops and race conditions.
9. Use concurrency cancellation only for superseded runs of the same ref; do not allow unrelated branches or manual release runs to cancel one another.
10. Each reported status must identify the exact commit SHA and workflow run.

## 7. Definition of done

A capability is complete only when:
- its implementation is connected to an existing EKTA authority or an approved upstream adapter;
- exact source revision and license obligations are recorded;
- Android API/ABI compatibility is established;
- tests cover positive, negative, lifecycle and resource-limit cases;
- documentation describes operational limits;
- CI evidence is linked to the exact commit;
- no unapproved main-branch change, merge, release or publication occurred.

## 8. Current orchestration status

- EKTA native reuse map: RESEARCHED.
- External candidate matrix: RESEARCHED; source acquisition not approved.
- API 37.1 build alignment: COMMITTED; CI rerun not yet evidenced.
- Full test/security/emulator gates: NOT RUN on corrected head.
- APK: NOT BUILT.
- PR #297: OPEN; no merge.
