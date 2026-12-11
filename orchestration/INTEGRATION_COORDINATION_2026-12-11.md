# EKTA Integration Coordination Baseline — 2026-12-11

**Document ID:** EKTA-ORCH-COORD-2026-12-11  
**Status:** PROPOSED — operational snapshot; refresh before each integration decision  
**Repository:** `metsam-mastem/EKTA`  
**Inspected main:** `5e61130fe24be136dfe77fb2f2eefd73702bef68`  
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
| #105 | Creative Arts & Engineering Atlas |
| #106 | Identity, biometrics and defensive security atlas |
| #111 | Engineering Guide team operating model |

PR #98 is CLOSED / NOT MERGED and is a duplicate VIA candidate superseded by #101. Preserve its branch/history; do not merge it.

## 4. Current open PR inventory

Snapshot observed from GitHub on 2026-12-11. Mergeability and checks can change; refresh metadata and exact-head CI before acting.

| PR | Scope | Current condition |
|---|---|---|
| #7 | Concept-series archive intake | BLOCKED: transfer completeness, provenance, licensing and canonical-ID collision remain unresolved. Preserve this PR and branch; no promotion until all intake gates pass. |
| #94 | CI security hardening and adversarial assessment | Head CI PASS on `d41e058`; 7 commits ahead / 41 behind current main by comparison. GitHub currently reports mergeable, but the base is stale; reconcile and rerun checks. |
| #95 | Commercial adjudication and remediation | Head CI PASS on `a1d088e`; 7 commits ahead / 41 behind current main. GitHub reports not mergeable. Reconcile shared README navigation and refresh evidence before review. |
| #107 | Scientific and engineering atlas | Head CI PASS on `90544a7`; 9 commits ahead / 1 behind current main. GitHub reports not mergeable; reconcile current base and review source coverage. |
| #108 | Electronics, digital logic and processor atlas | Head CI PASS on `1b22299`; 15 commits ahead / 1 behind current main. GitHub reports mergeable; review shared HES/repository-map changes against current main before any integration. |
| #109 | Integration coordination baseline | This PR; this update corrects its stale snapshot. Branch was 2 commits ahead / 40 behind current main before this update. Re-run validation on the updated head. |

## 5. Confirmed and resolved collision register

### Resolved by merged changes
- **#97 / #106 — `taxonomy/domains.yml`:** separate domain additions are now integrated; validate the resulting registry on current main.
- **#97 / #108 — `docs/HARDWARE_ENGINEERING/README.md`:** #97 is merged; #108 must append its EDPA cross-link to the current HES file, not replace the merged content.
- **#102 / #108 — `docs/REPOSITORY_MAP.md`:** #102 is merged; #108 must preserve the robotics map entry while adding EDPA.
- **#98 / #101 — VIA:** #101 is merged; #98 remains closed and must not be reintroduced.
- **#99 / #102 — processing engines:** #99 and #102 are merged. The robotics registry is a domain specialization; it must conform to the common processing contract and must not become a competing universal registry.

### Still requiring serialization or porting
- **Root README:** #95, #107 and #108 all modify `README.md`; serialize navigation integration and preserve every current-main section.
- **Current-main reconciliation:** #94 and #95 are substantially behind main; #107 and #108 are one commit behind by compare results. Re-evaluate each exact head/base pair before integration.
- **Shared documentation:** #108 also touches HES and repository navigation; compare its full changed-file set with merged #97 and #102 content before applying.
- **Security hardening:** #94 has successful CI on its recorded head, but its branch is stale relative to main; rebase/port and rerun all checks before considering merge.
- **Commercial evidence:** #95 is an evidence-scoped readiness assessment, not a production certification or market validation.
- **Archive intake:** #7 remains blocked on provenance, license and identity checks; no automatic canonical promotion.
- **Coordination metadata:** regenerate this snapshot after every integration wave and record the exact inspected main SHA.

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

- Current main at inspection: `5e61130fe24be136dfe77fb2f2eefd73702bef68`.
- Merged PR history confirmed: #93, #96, #97, #99, #100, #101, #102, #103, #104, #105, #106, #111.
- Open PR inventory confirmed: #7, #94, #95, #107, #108, #109.
- Closed, not merged duplicate candidate: #98; preserve its history and do not reintroduce its VIA content.
- Mainline GitHub Actions run `48707936455`: PASS, including all listed validation, unit, integration, frontend and graph-export steps.
- PR-head CI observed PASS: #94 (two workflows), #95, #107, #108 and #109 (before this document update). #7 was not independently revalidated in this inspection.
- This document is a coordination projection; individual subsystem specifications and canonical registries remain authoritative.
