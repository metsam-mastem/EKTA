# EKTA Integration Coordination Baseline — 2026-12-11

**Document ID:** EKTA-ORCH-COORD-2026-12-11  
**Status:** PROPOSED — operational snapshot; refresh before each integration decision  
**Repository:** `metsam-mastem/EKTA`  
**Inspected main:** `a008dae613dcfa3bf39b731709ff8065ec80cc85`  
**Purpose:** coordinate parallel engineering, science, knowledge and product work without duplicating canonical authorities or losing unmerged work.

## 1. Integration objective

EKTA is one governed knowledge and engineering environment with multiple specialist domains and independently scoped implementation workstreams. Parallel research and isolated implementation are allowed; competing canonical stores, taxonomies, registries, runtimes and identity authorities are not.

The repository and its accepted canonical records remain authoritative. Specialist domains may own bounded models and implementations, but must reuse shared taxonomy, identity, provenance, evidence, graph, search, security, approval and verification contracts.

## 2. Canonical authority map

| Concern | Authority | Integration constraint |
|---|---|---|
| Classification | `taxonomy/territories.yml`, `domains.yml`, `layers.yml`, `knowledge-types.yml`, `relations.yml` | Preserve orthogonal axes and stable IDs; no parallel master taxonomy. |
| Canonical knowledge | `encyclopedia/` and specialist canonical record families | One stable identity per concept; specialist documents cross-reference canonical records. |
| Evidence and provenance | `research/`, `references/`, claim/source/evidence contracts | Material claims require source, version/context, provenance and maturity. |
| Graph and search | `runtime/ekta_runtime/graph.py`, `search.py`, `maps/` | Projections must disclose coverage and remain rebuildable from canonical sources. |
| Processing engines | `schemas/processing-engine.schema.json`, `orchestration/processing-engines.yml`, `runtime/ekta_runtime/processing.py` | Common plan-only capability contract; domain catalogs extend rather than replace it. |
| Agents and orchestration | Existing agent/plugin/workflow contracts and `orchestration/` | Registration is not authorization; execution remains policy-gated and fail-closed. |
| Projects and implementations | `projects/`, `runtime/`, `integrations/` | Keep subsystem ownership local; connect through typed interfaces and crosswalks. |
| Verification | `tools/`, `tests/`, `.github/workflows/` | Evidence is scoped to exact commit, environment and executed checks. |

## 3. Mainline integration state

The following PRs are merged into main and must be treated as accepted repository history, subject to post-merge verification:

| PR | Integrated scope |
|---|---|
| #93 | Engineering Fabric integration-contract foundation |
| #96 | Universal Engineering & Intelligence Laboratory (UEIL) |
| #97 | Smart building automation atlas |
| #99 | Common processing-engine registry and plan-only pipeline planner |
| #101 | Vision Intelligence Agent foundation (canonical VIA PR) |
| #102 | Robotics and intelligent manufacturing foundation |
| #103 | Computational intelligence and autonomous systems atlas |
| #104 | Knowledge library, lexicon and reference system |
| #106 | Identity, biometrics and defensive security atlas |

PR #98 is CLOSED / NOT MERGED and is a duplicate VIA candidate superseded by #101. Preserve its branch/history; do not merge it.

## 4. Current open PR inventory

Snapshot observed from GitHub on 2026-12-11. Mergeability and checks can change; refresh metadata and exact-head CI before acting.

| PR | Scope | Current condition |
|---|---|---|
| #7 | Concept-series archive intake | BLOCKED: incomplete transfer, provenance/license review, canonical ID collision and stale branch. Do not merge until all intake acceptance gates pass. |
| #94 | CI security hardening and adversarial assessment | Non-draft; CI audit fix and identifier declaration correction are in progress. Mainline base is stale; require refreshed checks and security review. |
| #95 | Commercial adjudication and remediation | Non-draft; CI passed on recorded head, but base is stale and mergeability is false. Root README integration must be reconciled. |
| #100 | Knowledge Intelligence: graph/vector/forest/interpretation | Draft; strict-reference defect fixed on branch and CI rerun passed, but branch is behind main and not mergeable. Port/reconcile before review. |
| #105 | Creative Arts & Engineering Atlas | Non-draft; CI passed on recorded head, but base is stale and mergeability is false. Root README integration must be reconciled. |
| #107 | Scientific & Engineering Systems Atlas | Draft; strict-reference declaration corrected; latest push validation passed. Base is stale and mergeability is false. Depends on accepted #99; references #100 only as a proposal. |
| #108 | Electronics, Digital Logic & Processor Atlas | Non-draft; strict-reference declaration corrected; latest push validation was pending at snapshot. Base is stale and mergeability is false. HES navigation and repository-map edits require current-main reconciliation. |
| #109 | Integration coordination baseline | Draft; this document is being refreshed because the prior PR snapshot became stale after mainline merges. |
| #110 | Engineering Guide Agent | Draft; new proposal on current mainline; CI pending at snapshot. |

## 5. Confirmed and resolved collision register

### Resolved by merged changes
- **#97 / #106 — `taxonomy/domains.yml`:** separate domain additions are now integrated; validate the resulting registry on current main.
- **#97 / #108 — `docs/HARDWARE_ENGINEERING/README.md`:** #97 is merged; #108 must append its EDPA cross-link to the current HES file, not replace the merged content.
- **#102 / #108 — `docs/REPOSITORY_MAP.md`:** #102 is merged; #108 must preserve the robotics map entry while adding EDPA.
- **#98 / #101 — VIA:** #101 is merged; #98 remains closed and must not be reintroduced.
- **#99 / #102 — processing engines:** #99 and #102 are merged. The robotics registry is a domain specialization; it must conform to the common processing contract and must not become a competing universal registry.

### Still requiring serialization or porting
- **Root README:** #95, #105 and #107 all modify `README.md`; compare and apply their independent navigation additions to current main in a serialized integration sequence.
- **Current-main reconciliation:** #94, #95, #100, #105, #107 and #108 have bases older than current main. A green check on an old merge base is not current-main validation.
- **Knowledge Intelligence dependency:** #107 references #100 as a proposal. Do not describe graph/vector/forest runtime capabilities as implemented; keep all indexes as rebuildable projections.
- **Coordination metadata:** #109 and all generated inventories must be refreshed from the resulting main revision after every integration wave.

## 6. Specialist integration contracts

Every workstream must publish:
1. Stable identity, owner, canonical path and lifecycle status.
2. Scope, explicit exclusions and non-goals.
3. Shared authorities reused and any bounded specialist ownership.
4. Typed inputs, outputs, events and interfaces.
5. Dependencies with minimum compatible revisions.
6. Source register, test evidence, exact commit and unresolved limitations.
7. Taxonomy, canonical-concept and cross-domain crosswalks.
8. Maturity distinctions: PROPOSED, RESEARCHED, IMPLEMENTED, VERIFIED, VALIDATED, NOT_RUN and BLOCKED.

## 7. Merge acceptance gates

A PR is eligible for merge only when all applicable conditions pass:

- [ ] Base and head SHAs are current and recorded.
- [ ] Scope and affected canonical authorities are explicit.
- [ ] No duplicate IDs, taxonomies, registries, graph stores or execution authorities are introduced.
- [ ] Shared-file conflicts are resolved against current main.
- [ ] Schemas parse and validate against their declared dialect.
- [ ] Taxonomy, identifier, relationship, source and link validators pass.
- [ ] Required unit/integration tests and GitHub Actions pass on the exact head.
- [ ] Security, privacy, safety, license and supply-chain boundaries are reviewed where applicable.
- [ ] Documentation distinguishes proposed, implemented, tested and validated behavior.
- [ ] No unrelated paths are deleted, renamed or silently rewritten.
- [ ] Owner approval is recorded for governance, canonical taxonomy, licensing and other owner-gated changes.

Evidence states are PASS, FAIL, NOT RUN and BLOCKED. Open, draft-free or mergeable PR state is not evidence of correctness.

## 8. Parallel-work operating rules

1. Parallelize isolated research and specialist documentation; serialize writes to shared taxonomy, root navigation, registries and canonical maps.
2. Maintain one authoritative owner per shared capability; specialist domains publish extensions and adapters.
3. Add before replacing. Preserve IDs, provenance, history and existing records.
4. A proposal is not a dependency until the consuming workstream records the contract and minimum revision.
5. A catalog entry is not an implemented engine; a schema is not a running service; simulation is not physical validation.
6. Generated inventories, graph exports and indexes must record generator and source revision and be reproducible.
7. Cross-domain relationships must be typed, provenance-backed and reviewable.
8. Validate dependency cycles, duplicate ownership, incompatible contracts and unresolved references before declaring repository-wide coherence.

## 9. Current determination

Mainline now contains the core shared integration foundations and several specialist domains. Remaining work includes stale-branch reconciliation, shared-navigation porting, a security CI audit correction, final EDPA and science-atlas integration, commercial-readiness evidence review, and the blocked archive intake.

Repository-wide coherence remains **IN PROGRESS**. No claim of complete integration, full corpus coverage, production readiness or complete security validation is made.

## 10. Evidence snapshot

- Current main: `a008dae613dcfa3bf39b731709ff8065ec80cc85`
- Merged PR history: #93, #96, #97, #99, #101, #102, #103, #104, #106.
- Open PR inventory: #7, #94, #95, #100, #105, #107, #108, #109, #110.
- Closed duplicate candidate: #98.
- This document is a coordination projection; individual subsystem specifications and canonical registries remain authoritative.
