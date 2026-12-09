# YEKSOO Engineering Enablement — EKTA Integration Crosswalk
**Document ID:** YEE-INT-0001 · **Baseline:** `31aecf332a5921bc967d4f97159ef6f8595bd0cd` · **Status:** BASELINE OBSERVATION + PROPOSED INTEGRATION

| Existing asset | Existing responsibility | Enablement use | Prohibited duplication |
|---|---|---|---|
| `docs/INTEGRATION/UPDS_*`, `upds/` | Project documentation, records, continuity, lifecycle | Reuse project records and review boundaries | Second project-document registry |
| `docs/EKTA_STUDIO/` | Workbench architecture, knowledge model, tool adapters | Integrate control/inspection/workflow surfaces | Parallel IDE/UI |
| `docs/EKTA_UNIVERSE/` | Ecosystem topology, navigation, federation principles | Add operational compatibility and health contracts | Duplicate ecosystem map |
| `docs/TRACEABILITY_MODEL.md`, schemas | Claim, evidence and traceability | Reuse for evidence and lifecycle coverage | Second evidence ontology |
| `docs/REPOSITORY_COVERAGE.md` | Search/graph coverage limitations | Extend into repository-wide inventory | Claim current search covers all files |
| `runtime/ekta_runtime/search.py`, `graph.py` | Current search and concept graph projections | Adapters and benchmark targets | Second canonical search/graph |
| `docs/ANDROID_FORGE/` | Android Forge architecture | Federation test case | Absorb Android Forge |
| `docs/PAPERFORGE_ATLAS/` | Specialist print/color domain | Federation and ingestion test case | Duplicate print taxonomy |
| HES / Plugin Orchestration PR #64 | Proposed unmerged branch changes | Reconcile unique artifacts against main | Direct merge/copy of branch state |

## Baseline findings
UPDS has a bounded read-only registry foundation; complete lifecycle service remains incomplete. EKTA Studio has architecture/roadmap, not a proven complete IDE. EKTA Universe defines federation principles, not universal operational adapters. Traceability schemas exist, but repository-wide referential integrity remains incomplete. Repository coverage docs explicitly exclude many project/runtime/tools/tests/scripts roots from generic search and concept graph. PR #64 is OPEN/DRAFT/NOT MERGED; a maintainer comment records 90 commits ahead/4 behind in its then-current comparison and requires reconciliation. Its test results are branch-specific historical evidence, not current-main evidence.

## Integration sequence
1. Inventory existing registries, schemas, services, tests and owners.
2. Establish enablement capability registry and validate crosswalk paths.
3. Extend repository intelligence as read-only projections.
4. Extend source ingestion using source/evidence and UPDS review boundaries.
5. Reconcile PR #64 and overlapping orchestration work.
6. Connect orchestration to policy, approval, durable job state and evidence.
7. Add project adapters using EKTA Universe and Studio contracts.
8. Add workbench views/APIs after service contracts stabilize.
9. Apply clean-clone, recovery, security, license and release gates.

## Invariants
Preserve canonical paths and IDs. Do not duplicate taxonomy/graph vocabulary. Do not promote architecture documents to IMPLEMENTED. Cross-system writes use explicit contracts and optimistic concurrency. Promoted records retain source, revision, actor, reviewer and validation evidence. External execution is deny-by-default and isolated.
