# FontLab Autonomy and Operating Contract

## Goal

Allow FontLab to make useful, bounded progress from repository state and explicit task definitions without requiring the original chat. This contract does not authorize unrestricted self-modification, network access, font installation, publishing or destructive actions.

## Operating modes

| Mode | Allowed behavior |
|---|---|
| Offline | Local inventory, hashing, metadata, local builds and tests using installed tools |
| Hybrid | Explicit source sync, pinned revisions, checksum verification, license review and then offline work |
| Research | Read and register public documentation/papers; preserve citations and retrieval date |
| Agent-assisted | Suggest plans, summarize evidence, draft code/docs and run approved tests |
| Release | Human-approved packaging, signing, publishing and license confirmation only |

## Agent task contract

Every task must carry:
- task ID and objective;
- input paths and expected formats;
- allowed tools and network policy;
- expected outputs;
- acceptance tests;
- resource/time limits;
- risk level;
- human approval requirement;
- provenance and evidence location.

An agent must stop when the task exceeds its permission boundary or cannot establish source/license integrity.

## Permission tiers

- **P0 Observe:** read repository, inspect metadata, report.
- **P1 Local write:** create generated reports in designated work directories.
- **P2 Source edit:** propose source/documentation changes on a feature branch with tests.
- **P3 Network acquisition:** only pinned, explicitly approved sources; no execution of acquired code.
- **P4 Release/destructive:** human approval required; never automatic.

Default is P0/P1. P2 is branch-scoped. P3 and P4 require explicit authorization.

## Lightweight design

- Python standard library is the core.
- Optional engines are installed only when a workflow needs them.
- No always-running background daemon is required.
- SQLite and caches are rebuildable.
- No cloud model is required for core operations.
- Heavy engines are subprocess adapters, not imported into the core process where avoidable.
- Agent orchestration is event/task driven, not a permanently active multi-agent swarm.

## Recovery and continuity

The repository is the durable source of truth. On restart, read:
1. this contract;
2. `CONTINUITY_AND_HANDOFF.md`;
3. `PROGRESS.md`;
4. `ROADMAP.md`;
5. open issues/PRs and CI evidence.

Do not infer completion from an old chat summary. Re-check repository state and test evidence.

## Completion gates

- **G0 Documentation:** purpose, boundaries, setup and safety documented.
- **G1 Core:** CLI and data model work locally.
- **G2 Intake:** robust file discovery, hashes, metadata and reproducible reports.
- **G3 Engine adapters:** each adapter has version detection, invocation contract, tests and failure handling.
- **G4 Typography QA:** shaping, rendering, script coverage and regression tests.
- **G5 Interface:** local UI/API with no mandatory network dependency.
- **G6 Offline bundle:** pinned toolchain and reproducible setup for supported platforms.
- **G7 Product release:** licensing, accessibility, packaging, security and release evidence.

A gate cannot be marked complete without recorded evidence.
