# EMEW Upstream Reuse and Integration Matrix

**Document ID:** EKTA-EMEW-REUSE-0001  
**Revision:** 0.1.0  
**Status:** RESEARCHED — no third-party source code vendored or executed  
**Baseline:** EMEW PR #297, feature branch `feat/emew-android-workstation-foundation`

## 1. Decision

EMEW must accelerate by reusing existing EKTA contracts and selectively integrating mature upstream components. Do not rewrite Git, terminal emulation, PTY, syntax parsing, Linux userspace packaging, runtime acquisition, workflow planning, or source provenance when a compatible implementation already exists.

Reuse has three distinct levels:

1. **EKTA-native reuse:** consume existing schemas, registries, policy definitions, runtime contracts and tooling. Prefer this first.
2. **Upstream component integration:** add a narrow adapter around a pinned, license-compatible library or module.
3. **Reference-only adoption:** study architecture and workflows without copying source code.

A repository being public, popular, or useful is not sufficient for code acquisition.

## 2. Existing EKTA assets to reuse

| EMEW capability | Existing EKTA authority | Integration rule | Current maturity |
|---|---|---|---|
| Project generation/build contract | JARYAN Android Forge (JAF), `schemas/android-forge-project.schema.json`, `docs/ANDROID_FORGE/` | EMEW manifest stays JAF-compatible; do not create a second project manifest authority | JAF CLI foundation implemented; Gradle generation/build adapter incomplete |
| Plugin catalog and capability declarations | `orchestration/plugins.yml`, `schemas/plugin-manifest.schema.json` | Android app reads a generated/read-only projection or calls a bounded runtime API; no duplicate plugin registry | Registry + deterministic plan-only workflow planner |
| Workflow planning | `runtime/ekta_runtime/plugin_orchestrator.py`, `schemas/plugin-workflow.schema.json` | Reuse DAG ordering, dependency validation and blocked/planned semantics; execution remains separately gated | Plan-only; no process execution |
| Agent definitions | `orchestration/agents.yml`, `runtime/ekta_runtime/agent_factory.py`, `docs/AGENT_ECOSYSTEM/` | EMEW renders profiles and task plans; do not claim live autonomous agents | Descriptor generation and plan-only routing |
| Source acquisition/provenance | `SOURCE/`, `schemas/source-record.schema.json`, `references/sources/` | All runtime, library and model candidates pass the existing intake, license, pin, hash and validation lifecycle | Governance foundation |
| RAG/MCP integration | `docs/KNOWLEDGE_INTELLIGENCE/`, `runtime/ekta_runtime/instagram_mcp.py` | Reuse protocol boundaries and existing bounded MCP example; no generalized Android gateway claim | Architecture proposed; selected subsystem MCP exists |
| Runtime profiles | `docs/RUNTIME_MODES/`, `docs/EKTA_EXECUTION_ENVIRONMENT/` | Reuse OFFLINE/ONLINE/HYBRID vocabulary, capability boundaries and runtime declarations | Architecture/roadmap; execution broker not yet generalized |
| Git-native knowledge and evidence | canonical Git records, source/evidence contracts, repository validation workflows | Git remains canonical; SQLite/FTS/vector/graph on device are rebuildable projections | Existing repository infrastructure |

**Important:** these are not all executable runtime components. EMEW may consume an authority only through the interface and maturity level actually implemented. Documentation or a plan-only Python module is not proof of an Android execution service.

## 3. External project candidates

| Candidate | Relevant reusable pattern | License evidence | EMEW disposition |
|---|---|---|---|
| [TermFold](https://github.com/Bibarud/TermFold) | Kotlin/Compose shell, Termux terminal emulator, real PTY, PRoot, persistent Debian userland, ACP agent protocol | Apache-2.0 LICENSE file observed; audit all bundled dependencies and native components separately | **Priority A — component-level technical evaluation.** Inspect PTY/terminal adapter and PRoot packaging; do not copy the whole application |
| [MagicDesk](https://github.com/mekhontsev/magicdesk) | Android multi-window shell, Linux integration, PTY sessions, shared automation/MCP surface | GPL-3.0 LICENSE file observed | **Reference-only.** Strong architecture reference; GPL-3.0 creates copyleft obligations incompatible with casual source copying into a differently licensed app |
| [JCode](https://github.com/blamspotdev/j-code-android) | Native Kotlin/Compose IDE, embedded PRoot Ubuntu, editor buffer, LSP, native terminal | License not independently verified in this intake | **Priority B — architecture and module audit.** No source reuse until license and exact revision are verified |
| [VibeSpace](https://github.com/trixxexe/vibespace) | Native Android IDE, SAF workspace, JGit, Alpine userspace, PTY and local Git | License not independently verified in this intake | **Priority A — Git/workspace/editor integration study.** Verify license, Git implementation and runtime boundaries before acquisition |
| [Android-Terminal](https://github.com/ChimeraAnt-DEV/Android-Terminal) | Native PTY bridge, terminal emulator, Termux bootstrap, session manager, testable command policy | Repository-wide license and each imported Termux component require verification | **Priority B — terminal implementation reference.** No source copied pending license and dependency audit |
| [Acode](https://github.com/Acode-Foundation/Acode) | Android editor UX, command palette, Git/SSH workflows, plugins and preview | Existing EMEW register reports MIT; verify current pinned revision and third-party assets before reuse | **Reference-first.** Do not embed its full app or web editor into the native EMEW core |

### 3.1 Evidence limits

- TermFold's Apache-2.0 license file was retrieved from its repository. This does not automatically clear its bundled dependencies or native binaries.
- MagicDesk's GPL-3.0 license file was retrieved from its repository. Treat the application as reference-only unless a deliberate licensing decision approves a compatible distribution model.
- JCode, VibeSpace and Android-Terminal remain `NOASSERTION` for acquisition purposes in this matrix until the exact license file, commit and third-party notices are inspected.
- Repository README feature lists are discovery evidence, not proof that every feature works in the current release.
- No upstream commit SHA has yet been pinned for these candidates. All remain metadata-only.

## 4. Recommended acceleration sequence

| Order | Work package | Reuse target | Required evidence / exit gate |
|---:|---|---|---|
| 0 | Stabilize build platform and dependency graph | Official Android/Gradle toolchain | API 37.1 compile, strict dependency verification, lint and unit tests pass |
| 1 | Git operations | Existing EKTA Git workflows and VibeSpace/TermFold patterns; evaluate JGit or native Git backend | Clone/open/status/diff/log/commit tests; credentials never stored in workspace; safe path and repository boundary tests |
| 2 | PTY terminal | TermFold first; compare Android-Terminal and Termux terminal libraries | ARM64 PTY smoke tests, stdin/stdout/stderr, resize, Ctrl-C, lifecycle, session recovery, output quotas |
| 3 | Runtime provisioning | TermFold PRoot model and EKTA SOURCE artifact pipeline | Pinned ARM64 artifacts, license manifest, checksums, disk preflight, archive traversal tests, offline install/rollback |
| 4 | Editor and language tooling | VibeSpace/JCode patterns; Tree-sitter/LSP candidates already listed in EMEW source register | Large-file benchmark, syntax correctness, LSP cancellation, memory budget and accessibility tests |
| 5 | Agent integration | EKTA Agent Ecosystem + Plugin Orchestration plan-only APIs; ACP protocol from TermFold as an adapter candidate | Explicit per-tool grants, human approval, cancellation, audit trail; no arbitrary process execution |
| 6 | MCP/RAG/knowledge | Existing EKTA ICI MCP implementation and Knowledge Intelligence contracts | Read-only resources first; transport/auth/schema tests; source revision and provenance retained |
| 7 | Device integration | Existing EKTA capability policy + optional Shizuku API candidate | Operation-specific permissions, device/API matrix, revocation and negative security tests |

## 5. Runtime architecture constraints

- The Android UI must never execute arbitrary command strings.
- Every execution request is a structured operation: executable identity, argv, working directory, environment allowlist, capability, quota, timeout and cancellation handle.
- PTY is a separate session backend; do not extend the current one-shot diagnostic runner into an unrestricted shell.
- Linux userspace belongs in app-private storage. Shared storage/SAF is for user-selected document exchange, not a Linux root filesystem.
- Runtime packages must be fetched through EKTA SOURCE and verified before extraction or execution.
- Git operations must remain project-scoped and must not expose credentials to logs, agents or exported bundles.
- MCP tools and agents must use the same capability policy and audit boundary; protocol connectivity is not authorization.
- Device access is optional and operation-scoped. No root, Shizuku, overlay or broad storage capability is assumed.

## 6. Acquisition gate

For every upstream code candidate, record:
1. canonical repository URL and exact commit SHA;
2. repository and per-component license, copyright and NOTICE files;
3. transitive dependencies and their licenses;
4. Android min/compile/target API, ABIs, NDK/Gradle/JDK requirements;
5. artifact hashes and reproducible acquisition instructions;
6. security advisories and maintenance status;
7. a minimal adapter boundary and tests proving compatibility;
8. attribution and update/rollback procedure.

Until these fields are complete, the candidate remains `DISCOVERED` / `METADATA_ONLY`. No source code or binary is vendored by this document.

## 7. Primary references

- [EKTA JARYAN Android Forge](../ANDROID_FORGE/README.md)
- [EKTA SOURCE](../../SOURCE/README.md)
- [EKTA SOURCE artifact pipeline](../../SOURCE/architecture/ARTIFACT_PIPELINE.md)
- [EKTA Plugin Orchestration](../PLUGIN_ORCHESTRATION/README.md)
- [EKTA Agent Ecosystem](../AGENT_ECOSYSTEM/README.md)
- [EKTA Runtime Modes](../RUNTIME_MODES/README.md)
- [EKTA Knowledge Intelligence](../KNOWLEDGE_INTELLIGENCE/README.md)
- [TermFold architecture](https://github.com/Bibarud/TermFold)
- [MagicDesk architecture](https://github.com/mekhontsev/magicdesk)
- [JCode architecture](https://github.com/blamspotdev/j-code-android)
- [VibeSpace architecture](https://github.com/trixxexe/vibespace)
- [Android-Terminal architecture](https://github.com/ChimeraAnt-DEV/Android-Terminal)
- [Android Compose setup and API requirements](https://developer.android.com/develop/ui/compose/setup-compose-dependencies-and-compiler)
- [Android Gradle compileSdk configuration](https://developer.android.com/build)
- [GitHub Actions with Gradle](https://docs.gradle.org/current/userguide/github-actions.html)
