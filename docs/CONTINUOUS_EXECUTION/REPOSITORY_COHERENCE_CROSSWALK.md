# PPE Repository Integration & Coherence Crosswalk

**Document ID:** EKTA-PPE-INT-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — repository-level mapping based on inspected source files; runtime behavior is not implied  
**Scope:** Persistent Project Execution (PPE), EWAR, WBR, UCM, orchestration, evidence, repository intelligence and continuity

## 1. Integration objective

PPE is an end-to-end capability assembled from existing EKTA subsystems. Its purpose is to coordinate durable project runs across model sessions and context windows. It must not become an isolated project, a second scheduler, a second memory store, a second agent registry, or a second artifact repository.

The repository remains the canonical source of reviewed code, contracts, decisions and evidence. Operational run state belongs in a transactional runtime ledger; private context and sensitive payloads must not be copied into public Git.

## 2. Canonical ownership and reuse decisions

| Concern / asset | Existing canonical owner and paths | PPE responsibility | Duplication disposition |
|---|---|---|---|
| Workbench entry, operator interaction | EKTA Studio / UWIA; `docs/EKTA_STUDIO/`, `docs/UNIVERSAL_WORKBENCH/` | Expose run status, pause/resume and handoff through existing workbench surfaces | No new standalone workbench |
| Integration facade | EWAR; `docs/EWAR/`, `runtime/ekta_runtime/ewar.py` | Discover PPE capability and project a governed operator entry point | EWAR remains facade; no run ledger or scheduler |
| Bounded artifact execution | WBR; `docs/WBR/`, `runtime/ekta_runtime/wbr.py`, `schemas/wbr/` where present | Execute only validated, enabled work-package operations and return artifact/evidence references | WBR remains execution owner; current text-file packaging is not a general worker |
| Workflow DAG and capability checks | Plugin Orchestration; `orchestration/plugins.yml`, `schemas/plugin-workflow.schema.json`, `runtime/ekta_runtime/plugin_orchestrator.py` | Reuse deterministic dependency planning and capability policy | No PPE DAG engine or plugin registry |
| Agent identity and profiles | Agent Ecosystem; `orchestration/agents.yml`, `runtime/ekta_runtime/agent_factory.py`, `docs/AGENT_ECOSYSTEM/` | Select registered agents through existing capability-constrained routing | No PPE agent catalog |
| Durable memory and scoped context | UCM; `docs/UCM/`, `schemas/ucm/`, existing UCM runtime | Store project memory, decision/event references and compact context packages through UCM contracts | No PPE memory database or duplicate memory schema |
| Context framing and relevance | DARBAST; `architecture/darbast/` | Apply scope, relevance, freshness and context-budget rules | No separate context-frame model |
| Cross-system contracts | Engineering Fabric; `architecture/engineering-fabric/` | Use typed adapter and capability boundaries | No parallel integration fabric |
| Evidence and provenance | Existing EKTA evidence/claim/traceability contracts, Git revision and test artifacts | Bind every completion claim to exact revision, command, result and digest | No separate evidence authority |
| Artifact bytes and resource storage | Existing WBR artifact output and resource/archive storage conventions | Store immutable outputs by digest and reference them from run records | No new general-purpose artifact vault |
| Runtime modes and deployment | `docs/RUNTIME_MODES/`, `docs/EKTA_UNIVERSE/ARCHITECTURE.md` | Declare offline/hybrid/online behavior and failure semantics | One shared contract, not three divergent implementations |
| Cross-domain orchestration knowledge | `docs/ORCHESTRATION_ATLAS/` | Reuse architecture, lifecycle and resource-control concepts | Atlas remains reference architecture, not a second runtime |
| Repository structure and ownership | `docs/REPOSITORY_MAP.md`, `docs/REPOSITORY_INTEGRATION_MAP.yml` | Register PPE path and authority; link its crosswalk | These remain the repository-level navigation/ownership authorities |
| Repository-wide integrity and consolidation | `docs/audits/EKTA_REPOSITORY_AUDIT_EXECUTION_PLAN_2026-12-20.md`, `docs/ENGINEERING_ENABLEMENT/` | Consume A0–A11 audit outputs and report unresolved dependencies | PPE does not create a competing repository audit engine |

## 3. Data and control flow

```text
User / API / Studio
        |
        v
      EWAR  ------------------------------+
        |                                  |
        v                                  v
   PPE Run Coordinator                Operator controls
        |
        +----> Plugin Orchestration: validate DAG, grants and dependencies
        |
        +----> Agent Ecosystem: resolve eligible agent profile
        |
        +----> UCM + DARBAST: assemble scoped, budgeted context
        |
        +----> WBR: dispatch bounded, authorized work package
        |
        +----> Evidence contracts: record revision, result and digest
        |
        +----> Transactional run ledger: state, lease, idempotency, events
        |
        +----> Git: reviewed source/contracts/decisions only
```

The run ledger is operational state, not canonical knowledge. UCM is the owner of durable memory representation; the run ledger owns transactional execution state. Evidence records point to immutable artifacts; they do not duplicate artifact bytes.

## 4. Similarity and overlap adjudication

The following items are related but are not interchangeable:

1. **PPE run vs WBR job:** a PPE run is a project-level aggregate with multiple work packages, decisions and acceptance gates. A WBR job is a bounded execution request. PPE may reference one or more WBR jobs; it must not redefine WBR job semantics.
2. **PPE package DAG vs Plugin Orchestration DAG:** PPE stores the approved work breakdown and run-level progress; Plugin Orchestration remains the canonical planner for plugin/task dependencies and capability checks. Any mapping must preserve both identities and avoid a second planner.
3. **PPE checkpoint vs UCM memory record:** a checkpoint is a transactional recovery boundary. UCM records are durable, provenance-aware memory/context. A checkpoint may reference UCM records but is not a replacement for them.
4. **PPE context bundle vs DARBAST frame:** a context bundle is a bounded invocation payload; DARBAST supplies context framing semantics and relevance. The bundle records source IDs, exclusions, revision and digest.
5. **PPE evidence reference vs artifact:** evidence is a claim/result with provenance. The artifact is the immutable output bytes. Link them by digest; do not conflate them.
6. **PPE orchestration vs EWAR:** EWAR is the integration facade and safe discovery/invocation surface. It must not become the persistent scheduler or the source of run state.
7. **PPE repository coherence vs repository audit:** PPE consumes repository inventory, ownership and duplicate reports from the existing audit plan. It does not duplicate A0–A11.

No duplicate-looking file, schema, registry entry or module is deleted or merged solely by name similarity. A future consolidation requires exact-path evidence, semantic comparison, owner review, successor mapping and migration tests.

## 5. Repository consolidation work packages

These packages extend and consume the existing repository audit plan; they do not replace it.

| Work package | Reused baseline | Required output | Acceptance condition |
|---|---|---|---|
| RC-01 — Source inventory | A0/A2 and repository map | Exact-revision inventory of PPE-related docs, schemas, code, tests and workflows | Every related asset has path, owner, authority and maturity |
| RC-02 — Ownership graph | A5 and integration map | Typed links among PPE, EWAR, WBR, UCM, DARBAST, orchestration and evidence | Every critical edge has a canonical owner and contract |
| RC-03 — Overlap adjudication | A3/A4 | Candidate duplicates and overlap decisions with provenance | No automatic deletion; all dispositions are reviewable |
| RC-04 — Context/data boundary | UCM integration and DARBAST | Context selection, exclusion, privacy and digest contract | Cross-project isolation and bounded context tests |
| RC-05 — Runtime implementation | WBR and orchestration roadmaps | Durable run/package/event/checkpoint ledger and resume coordinator | Restart, idempotency, lease and recovery tests |
| RC-06 — Repository coverage | Repository Coverage and Engineering Enablement | Search/graph/index coverage for PPE and connected owners | Coverage limitations and unresolved references are explicit |
| RC-07 — Operator integration | EWAR and EKTA Studio | Run status, pause/resume, approval and evidence projections | No duplicate UI state authority; API/UI contracts pass |
| RC-08 — Acceptance and handoff | TEIR and audit A11 | Exact-head test evidence, residual blockers and next checkpoint | No mandatory NOT RUN/FAIL/BLOCKED criterion hidden |

### Execution ordering

- RC-01, RC-02 and RC-06 may run as independent read-only work.
- RC-03 depends on inventory and semantic evidence.
- RC-04 and RC-05 require schema/owner alignment before implementation.
- RC-07 depends on stable run APIs and authorization boundaries.
- RC-08 is the final evidence reconciliation.
- Writes to shared maps, schemas and README indexes must be serialized.

## 6. Canonical path policy

- PPE specification and crosswalk: `docs/CONTINUOUS_EXECUTION/`.
- PPE run-record contract: `schemas/ppe/`, only for the run aggregate contract not already owned by an existing schema.
- Runtime implementation: extend WBR/runtime orchestration/UCM through reviewed adapters; do not add a parallel top-level runtime package.
- Repository ownership: `docs/REPOSITORY_INTEGRATION_MAP.yml`.
- Human navigation: `docs/REPOSITORY_MAP.md` and existing subsystem READMEs.
- Tests: colocate with the canonical runtime owner and follow existing test conventions.
- Private run payloads, prompts containing private data, credentials and raw chat exports: outside public Git.

## 7. Current evidence and limitations

- Repository files and ownership descriptions were inspected on the PPE feature branch.
- WBR currently documents and implements bounded text-file packaging; this does not establish a general-purpose worker.
- Plugin Orchestration implements deterministic plan-only DAG validation; it does not execute jobs.
- EWAR currently exposes a read-only inspection allowlist; it is not a persistent scheduler.
- UCM runtime and full cross-session recovery remain separately staged; documentation does not establish production persistence.
- PPE architecture, prompt protocol, execution control and run schema are specifications. A SQLite run-ledger library and focused test cases have been added on this feature branch; test execution is **NOT RUN**. Runtime API integration, worker scheduling/execution, process-restart recovery, cross-session model renewal and end-to-end acceptance remain **NOT RUN**.

## 8. Required next implementation increments

1. Reconcile the PPE run-record schema with existing task, event, evidence and UCM contracts.
2. Add a migration-safe local SQLite ledger under the existing WBR persistence boundary, after owner/schema review.
3. Implement append-only event sequencing, idempotency keys, lease expiry and checkpoint verification.
4. Add a resume coordinator that calls the existing planner and bounded WBR operations; no arbitrary shell or automatic publication.
5. Add fault-injection tests for process restart, duplicate submission, stale lease, digest mismatch, context budget and project isolation.
6. Expose read-only status and explicit operator controls through EWAR/Studio.
7. Run exact-head CI and a clean-process recovery drill; record results before promoting maturity.

## 9. Decision rule

When two assets appear similar, choose the owner by responsibility and contract—not by directory name, file age or implementation convenience. Keep one canonical authority, allow multiple projections/adapters, and preserve provenance for every superseded or merged artifact.
