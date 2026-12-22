# YEKSOO Engineering Enablement — EKTA Integration Crosswalk
**Document ID:** YEE-INT-0001 · **Baseline:** `06c4a67a48e142d542f413d805e4d4451cd7b3a1` · **Status:** BASELINE OBSERVATION + PROPOSED INTEGRATION

| Existing asset | Existing responsibility | Enablement use | Prohibited duplication |
|---|---|---|---|
| `docs/INTEGRATION/UPDS_*`, `upds/` | Project documentation, records, continuity, lifecycle | Reuse project records and review boundaries | Second project-document registry |
| `docs/EKTA_STUDIO/` | Workbench architecture, knowledge model, tool adapters | Integrate control/inspection/workflow surfaces | Parallel IDE/UI |
| `docs/EKTA_UNIVERSE/` | Ecosystem topology, navigation, federation principles | Add operational compatibility and health contracts | Duplicate ecosystem map |
| `docs/TRACEABILITY_MODEL.md`, schemas | Claim, evidence and traceability | Reuse for evidence and lifecycle coverage | Second evidence ontology |
| `docs/REPOSITORY_COVERAGE.md` | Search/graph coverage limitations | Extend into repository-wide inventory | Claim current search covers all files |
| `runtime/ekta_runtime/search.py`, `graph.py` | Current search and concept graph projections | Adapters and benchmark targets | Second canonical search/graph |
| `docs/PLUGIN_ORCHESTRATION/README.md`, `orchestration/plugins.yml`, `runtime/ekta_runtime/plugin_orchestrator.py` | Mainline plugin registry, policy, DAG validation and plan-only API | Extend with durable jobs, approval service, isolated execution and audit | Second plugin registry/planner |
| `docs/HARDWARE_ENGINEERING/` | HES domain architecture, lifecycle and initial research dossiers | HES is an integration/test domain for ingestion and federation | Duplicate HES architecture or tool catalog |
| `docs/ANDROID_FORGE/` | Android Forge architecture | Federation test case | Absorb Android Forge |
| `docs/PAPERFORGE_ATLAS/` | Specialist print/color domain | Federation and ingestion test case | Duplicate print taxonomy |
| PR #64 | Open draft with remaining navigation/continuity/active-work reconciliation | Review unique additive docs against latest main | Direct merge of stale branch |

## Baseline findings
UPDS has a bounded read-only registry foundation; complete lifecycle service remains incomplete. EKTA Studio has architecture/roadmap, not a proven complete IDE. EKTA Universe defines federation principles, not universal operational adapters. Traceability schemas exist, but repository-wide referential integrity remains incomplete. Repository coverage docs explicitly exclude many project/runtime/tools/tests/scripts roots from generic search and concept graph.

Mainline commit `6bf2420022d3d9a479bc69af70f52cf81184eea9` includes PR #70, which merged HES foundations and a plan-only Plugin Orchestration slice. The mainline plugin control plane has declarative manifests, deny-by-default capability checks, dependency/DAG validation, deterministic plan preview and read-only API endpoints. It does not execute plugin code, provide a persistent queue/event bus, sandbox, remote workers or device operations.

PR #64 remains OPEN/DRAFT/NOT MERGED for separate navigation, continuity and active-work documentation reconciliation. It is not the source of the mainline plugin planner. Do not merge it as-is.

Latest mainline continuity reconciliation `06c4a67a48e142d542f413d805e4d4451cd7b3a1` updates five continuity/onboarding/architecture paths with 83 additions and zero deletions. This reconciliation is included in the YEKSOO feature branch without overwriting those changes.

## Integration sequence
1. Inventory existing registries, schemas, services, tests and owners.
2. Establish enablement capability registry and validate crosswalk paths.
3. Extend repository intelligence as read-only projections.
4. Extend source ingestion using source/evidence and UPDS review boundaries.
5. Extend mainline plugin orchestration rather than duplicating it; design durable job, approval, worker and audit layers.
6. Add project adapters using EKTA Universe and Studio contracts.
7. Add workbench views/APIs after service contracts stabilize.
8. Apply clean-clone, recovery, security, license and release gates.

## Invariants
Preserve canonical paths and IDs. Do not duplicate taxonomy/graph/plugin registry. Do not promote architecture docs to IMPLEMENTED. Cross-system writes use explicit contracts and optimistic concurrency. Promoted records retain source, revision, actor, reviewer and validation evidence. External execution is deny-by-default and isolated.
