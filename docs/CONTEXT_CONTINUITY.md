# EKTA Context Continuity Protocol

## Canonical resumption order
1. README.md
2. docs/USER_DOCUMENTATION_INDEX.md for end users; docs/PROJECT_CHARTER.md and docs/GOVERNANCE.md for project scope
3. docs/PROJECT_OVERVIEW.md and docs/KNOWLEDGE_ARCHITECTURE.md
4. docs/KNOWLEDGE_OPERATING_WORKFLOW.md and docs/AGENT_ONBOARDING.md
5. docs/IMPLEMENTATION_PLAN.md and docs/ROADMAP.md
6. docs/RUNTIME_ARCHITECTURE.md and CHANGELOG.md
7. latest relevant ADR/RFC
8. relevant taxonomy, schemas, records, runtime services, tests, and current GitHub Actions

## Non-negotiable rules
- Git repository is canonical project memory; chat memory is supplemental.
- An idea discussed in chat is not approved or committed by default.
- Record decisions in ADRs; unresolved proposals in RFCs.
- Separate intended design from implementation state.
- Preserve rejected alternatives and rationale when useful.
- Do not merge unrelated projects without explicit authorization.
- Do not silently change scope, IDs, schemas, or license.
- Inspect branch and repository state before editing.
- Report exact paths, commit/PR references, validation performed, and anything NOT_RUN.
- User documentation must describe the released code, not planned features.
- Update installation/manual/input documentation when runtime behavior changes.

## Current repository handoff — 2026-11-23

- Canonical repository: https://github.com/metsam-mastem/EKTA
- Default branch: main
- Documentation branch: docs/user-independence-v0.3
- Documentation PR: #4, merged
- Documentation merge commit: 82c2e8a58f7c8449a440822183d30a8fdf81a73f
- Baseline before documentation work: d66d8b13b8d24200af91f07c51b2df01ec131bcd
- Current repository handoff must be refreshed from the live main HEAD before any new implementation.
- Scope: Persian-first user documentation, setup, installation, manual, input/ingestion boundaries, recovery, troubleshooting, and AI/developer onboarding.
- Product baseline: Search/Explore Runtime 0.2 plus Operational Workspace 0.4; canonical knowledge remains Git-native and read-only from the UI.
- Runtime facts: Python 3.11+, FastAPI/Uvicorn, PyYAML, JSON Schema; local default 127.0.0.1:8000; selected Markdown/YAML/JSON indexing; deterministic lexical search.
- Known limitations: import is text-only staging (not canonical ingestion); editor creates local drafts only; restore only stages validated ZIPs; no semantic/AI search, auth/multi-user, public deployment hardening, Android package, or full Decision/Execution Labs.
- License remains undecided.
- Graph coverage remains incomplete; never present graph export as a complete ontology.
- PR #3 (integration/upds-documentation-architecture) is a separate open proposal. Its integration decision is PROPOSED pending explicit owner review; do not treat UPDS integration as approved or merged based only on the branch.
- Validation passed on documentation PR head d1463eefe9e7ceb17c8fdf39b862a2a10c04e12c: docs validation, 29 tests, frontend structural/JavaScript validation, and graph export. Post-merge CI on main is tracked separately.
- For a chat-independent continuation, this file plus README, Project Overview, Implementation Plan, Roadmap, Changelog, and current GitHub PR/Actions state are sufficient starting points.

## Operational Workspace v0.4 — PR #5

- Branch: `workbench/operational-suite-v0.4`
- PR: https://github.com/metsam-mastem/EKTA/pull/5
- Scope: onboarding wizard, first-run self-test, import staging, draft editor, backup/restore preview, documentation center.
- New runtime module: `runtime/ekta_runtime/workspace.py`; new UI: `runtime/web/workspace.html`; API routes under `/api/v1/workspace/`.
- Local staging root: `.ekta/workspace/`; `.ekta/` is gitignored.
- Import formats: Markdown/YAML/JSON text, max 1 MiB. Drafts remain outside `encyclopedia/concepts/`.
- Backup uses an explicit project path allowlist and excludes `.git`, environments, caches and secret files. Restore only validates and stores the ZIP; it never extracts or overwrites project files.
- Canonical Git knowledge remains protected; no automated promotion, Git commit/push, authentication, or public deployment hardening.
- Added `tests/test_workspace.py`; GitHub Actions run #146 on PR #5 head `37d8e892aa9cf9210c43231f5ffcf9464f67bcb7` completed SUCCESS (docs validation, unit/runtime tests, frontend validation, graph export).
- Detailed user and security docs: `docs/WORKSPACE_GUIDE.md`, `docs/SECURITY_AND_STAGING_MODEL.md`.
- PR #6 (`workbench/verification-hardening-v0.4`) merged as `883451d022eee25b5d59c21cf5f4aaa391a7a396`; CI run #176 on head `99c5870d14f3659d3a71147f9a97b49d1bf7064c` completed SUCCESS. It adds strict concept ID validation, duplicate-ID protection, bounded draft metadata, malformed YAML and restore traversal tests, and workspace frontend syntax/structure checks.
- Post-merge documentation line-break cleanup, explorer navigation/API table refinements, setup/installation updates, and UI hardening were committed directly to main; the latest main HEAD must be read before the next code change.

## Session handoff template
### Objective
### Confirmed decisions
### Repository revision
### Artifacts changed
### Evidence collected
### Tests/validation
### Open questions
### Risks/blockers
### Next smallest actionable step

## Missing context
Mark missing facts UNKNOWN. Do not guess. Conflicts between sources and decisions must be preserved and escalated for review.

## Memory hierarchy
Approved repository artifacts > accepted ADRs > verified sources and test evidence > issues/PRs > conversation summaries > unverified suggestions.

## Consolidated workstream integration — 2026-12-02

The current integration branch `integration/rebased-pr-batch-2026-12-02` carries the unique, non-conflicting file changes from PRs #8, #9, #10, #13, #19, #21, #22 and #23 onto the then-current mainline. Their shared navigation, changelog, continuity and CI files are reconciled separately to avoid overwriting newer content.

- The new MUA, VEL, USDO, orchestration, engineering-organization, UPDS, collaboration and GitHub Docs source foundations are linked from the root README and repository map.
- CI includes the corresponding validators and the VES test suite; exact-head results must be checked on this consolidated branch.
- UPDS registry/API remains a foundation slice; clean-clone recovery and independent backup restoration remain NOT_RUN until exercised.
- All new knowledge areas retain PROPOSED/research status where their source or domain review is incomplete.
- PR #7 remains blocked by the immutable ID collision and incomplete archive transfer. PR #25 remains pending external submodule/license and supply-chain review.


## Post-integration state — 2026-12-02

PR #28 was merged into `main` as commit `1f15ae4911a5dde98f934a4b071af18f0137a07c`. Consolidated exact-head GitHub Actions push run #46811213582 and pull-request run #46811219683 both passed. The source PRs #8, #9, #10, #13, #19, #21, #22 and #23 are closed as superseded; their branches and history remain preserved.

Merged mainline foundations now include semiconductor atlas (#27), EID (#26), UMSF (#11), VES (#20), ECPS (#24), plus the consolidated MUA, VEL, USDO, orchestration, engineering organization, UPDS, collaboration and GitHub Docs source foundations.

Open blocked drafts:
- PR #7: archive intake is incomplete and its proposed Operating System record collides with canonical ID EKTA-CON-000008. Keep staged; do not promote or merge until ID/provenance/hash reconciliation.
- PR #25: 3DCAP submodule integration awaits upstream license and supply-chain review. Do not vendor, execute or redistribute upstream material before approval.

The latest main commit and its CI must be checked before subsequent changes. Clean-clone recovery and independent backup restoration remain NOT_RUN.


## EID runtime v0.2.0 — 2026-12-02

PR #35 merged into main as `7b98e50ee6f57e59af9e7e310f7dee73c3802aa9`. It adds the evidence-aware EID runtime, five JSON schemas, component/package taxonomies, read-only API, local browser workbench at `/eid`, CLI validator and regression tests. Main CI run #46812590414 passed.

The 7N60C pilot case remains AMBIGUOUS. The UI/API do not write canonical records or infer a verified identity. EID path reads are constrained against symlink escape, schema inventory is validated, taxonomy cycles and filename/ID mismatches are rejected, case reads are defensive copies, and external source links are restricted to HTTP(S).

The semiconductor catalog now includes canonical concept records through EKTA-CON-000035. Numeric-only aliases (4004, 8080, 8051) are explicitly quoted as strings in YAML. PRs #33 and #36 were closed as superseded by PR #35.


## HES hardware and embedded engineering continuation — 2026-12-09

- User request: deeply research and lawfully reverse-engineer Altium Designer, Proteus, Arduino and Raspberry Pi; assess whether they belong in EKTA; preserve all findings and decisions outside chat.
- Current work branch: `feat/hardware-embedded-engineering-continuity`, created from main SHA `01dcfb4db44886120b742bc2d2938122e579169e`.
- Main exact-head CI at baseline: run [48378452929](https://github.com/metsam-mastem/EKTA/actions/runs/48378452929) SUCCESS on `01dcfb4db44886120b742bc2d2938122e579169e`.
- Proposed direction: integrate HES into EKTA's shared semantic, taxonomy, provenance and evidence core; keep Altium, Proteus, Arduino and Raspberry Pi as separate external engines behind replaceable, capability-restricted adapters.
- HES is a proposed descriptive workstream name; no stable HES ID prefix is allocated.
- Existing EID, semiconductor atlas and EKTA Studio adapter strategy are the existing foundations to reuse. Do not create parallel component identities, taxonomy or graph.
- HES documents: `docs/HARDWARE_ENGINEERING/README.md`, `ARCHITECTURE.md`, `RESEARCH_PLAN.md`, `DECISIONS.md`, `ROADMAP.md`.
- Session archive: `docs/PROJECT_CONTINUITY/CHAT_SESSION_ARCHIVE_2026-12-09_HES.md`.
- All new HES material is PROPOSED planning documentation. The four product dossiers, complete reverse engineering, runtime adapters, simulator execution, firmware build, flashing, device operations and physical validation remain NOT RUN / NOT IMPLEMENTED.
- Preserve every existing path, ID, taxonomy value, record, branch, PR, test, source and history. Expand additively; do not delete, bulk move, rename or overwrite.
- Existing open drafts #7 (canonical ID collision) and #25 (3DCAP licensing/supply-chain review) are unrelated and must remain untouched.
- Next: inspect actual current repository tree and namespace ownership; reconcile navigation/map; run exact-branch CI; open a reviewable draft PR; then begin primary-source research.


### HES official-source research update — 2026-12-09

Initial public-source dossiers and a source register now exist under docs/HARDWARE_ENGINEERING/. Altium's official SDK documentation describes .NET/C# extensions and schematic/PCB/project/library surfaces; Proteus documentation describes VSM mixed-mode SPICE simulation and MCU/firmware co-simulation, while a general public automation API was not verified in this pass; Arduino CLI is a documented machine interface with compile and upload as distinct operations; Raspberry Pi hardware/software and GPIO behavior are model-specific. See the four dossiers and SOURCE_REGISTER.md. This is a limited documentation review, not completed reverse engineering or runtime verification.


## EKTA HES seven-track development and plugin orchestration — 2026-12-09

Recovered user scope: items 1–7 are (1) EKTA foundation; (2) lawful reverse engineering of Altium Designer, Proteus, Arduino and Raspberry Pi; (3) integrated engineering lifecycle; (4) HES architecture; (5) nine HES subsystems plus Hardware Digital Twin; (6) three understanding levels; and (7) five Engineering Intelligence capabilities.

Durable artifacts:
- `orchestration/HES_PARALLEL_WORKSTREAMS.yml` — seven tracks and dependencies.
- `docs/EKTA_INTELLIGENCE/UNDERSTANDING_MODEL.md` — Level 1 Knowledge Storage, Level 2 Structural/Semantic Understanding, Level 3 Engineering Reasoning/Action; current capability vs target.
- `docs/HARDWARE_ENGINEERING/INTEGRATED_LIFECYCLE.md` — requirements through verification and knowledge feedback.
- `docs/HARDWARE_ENGINEERING/MODULE_CATALOG.md` — nine subsystems plus Hardware Digital Twin.
- `docs/PLUGIN_ORCHESTRATION/README.md` — plugin orchestration architecture and maturity boundaries.
- `schemas/plugin-manifest.schema.json`, `orchestration/plugins.yml`, `runtime/ekta_runtime/plugin_orchestrator.py`, `tests/test_plugin_orchestrator.py`.

Plugin orchestration currently provides declarative registry loading/validation, deny-by-default capability checks, DAG/cycle validation, deterministic parallel-wave planning, and read-only API preview. It does not execute external plugin code. Preserve this distinction in all status reports.


## HES / Plugin Orchestration exact-head verification — 2026-12-09

- Current branch head: `c6129b3bf89b8d3c493fc29d89f586d47ac9441e`.
- PR #64 remains OPEN / DRAFT / NOT MERGED: https://github.com/metsam-mastem/EKTA/pull/64
- Push CI run [48394184290](https://github.com/metsam-mastem/EKTA/actions/runs/48394184290): SUCCESS.
- Pull-request CI run [48394200910](https://github.com/metsam-mastem/EKTA/actions/runs/48394200910): SUCCESS.
- 204 unit/runtime tests and 19 VES tests passed on the verified branch revision.
- PR diff: 35 changed paths, 3,217 additions, one missing-final-newline marker deletion and zero removed paths.
- Plugin orchestration remains plan-only: no third-party code loading or execution, no persistent queue/event bus, no sandbox or remote workers, and no hardware/device operations.
