# EKTA Integration Coordination Baseline — 2026-12-11

**Document ID:** EKTA-ORCH-COORD-2026-12-11  
**Status:** PROPOSED — operational integration snapshot  
**Repository:** `metsam-mastem/EKTA`  
**Inspected main:** `7159ec14ac51b6565bc111c7fda3caed1712ccdd`  
**Snapshot:** 2026-12-11 03:45 UTC

## 1. Integration objective

EKTA is one governed knowledge and engineering environment with multiple specialist domains and independently scoped implementation workstreams. Parallel research and isolated implementation are allowed; competing canonical stores, taxonomies, registries, runtimes and identity authorities are not.

The repository and its accepted canonical records remain authoritative. Specialist domains may own bounded models and implementations, but must reuse shared taxonomy, identity, provenance, evidence, graph, search, security, approval and verification contracts.

## 2. Canonical authority map

| Concern | Authority | Integration constraint |
|---|---|---|
| Classification | `taxonomy/territories.yml`, `domains.yml`, `layers.yml`, `knowledge-types.yml`, `relations.yml` | Preserve orthogonal axes and stable IDs; no parallel master taxonomy. |
| Canonical knowledge | `encyclopedia/` and specialist canonical record families | One stable identity per concept; specialist documents cross-reference canonical records. |
| Evidence and provenance | `research/`, `references/`, claim/source/evidence contracts | Material claims require source, version/context, provenance and maturity. |
| Graph and search | `runtime/ekta_runtime/graph.py`, `search.py`, `maps/` | Projections disclose coverage and remain rebuildable from canonical sources. |
| Processing engines | `schemas/processing-engine.schema.json`, `orchestration/processing-engines.yml`, `runtime/ekta_runtime/processing.py` | Common plan-only capability contract; domain catalogs extend rather than replace it. |
| Agents and orchestration | Existing agent/plugin/workflow contracts and `orchestration/` | Registration is not authorization; execution remains policy-gated and fail-closed. |
| Projects and implementations | `projects/`, `runtime/`, `integrations/` | Keep subsystem ownership local; connect through typed interfaces and crosswalks. |
| Verification | `tools/`, `tests/`, `.github/workflows/` | Evidence is scoped to exact commit, environment and executed checks. |

## 3. Merged integration set

The following PRs are merged into main and are part of accepted repository history:

| PR | Integrated scope |
|---|---|
| #93 | Engineering Fabric integration-contract foundation |
| #95 | Commercial adjudication and remediation baseline |
| #95 | Commercial adjudication and remediation | MERGED. Evidence-scoped readiness assessment and remediation register are integrated; this is not a production or market certification. |
| #94 | CI security hardening and evidence-scoped adversarial assessment |
| #96 | Universal Engineering & Intelligence Laboratory (UEIL) |
| #97 | Smart building automation atlas |
| #99 | Common processing-engine registry and plan-only pipeline planner |
| #100 | Knowledge Intelligence architecture: graph, vector, forest and interpretation |
| #101 | Vision Intelligence Agent foundation; canonical VIA change |
| #102 | Robotics and intelligent manufacturing foundation |
| #103 | Computational intelligence and autonomous systems atlas |
| #104 | Knowledge library, lexicon and reference system |
| #105 | Creative Arts & Engineering Atlas (CAEA) |
| #106 | Identity, biometrics and defensive security atlas |
| #108 | Electronics, Digital Logic & Processor Engineering Atlas (EDPA) |
| #111 | Engineering Guide team operating model |

PR #98 is CLOSED / NOT MERGED and is superseded by #101. Do not reintroduce the duplicate VIA change set.

## 4. Current open PR inventory

Snapshot observed from GitHub on 2026-12-11. Re-fetch metadata, exact head, base and checks before any subsequent merge.

| PR | Scope | State and required action |
|---|---|---|
| #7 | Concept-series archive intake | DRAFT / BLOCKED. Archive transfer is incomplete; provenance/license review, hash verification, schema/taxonomy validation, relationship resolution and canonical ID collision reconciliation remain required. Do not merge. |

| #107 | Scientific & Engineering Systems Atlas | OPEN / DRAFT. Strict-reference label was corrected and previous branch validation passed. Branch was reconciled with main; require exact integrated-head CI and review before merge. |
| #109 | Integration coordination baseline | OPEN / DRAFT. This PR refreshes the snapshot after the merged integration set. Require exact-head validation before merge. |

No other open PRs were returned by the repository's current open-PR search at snapshot time.

## 5. Collision register

### Resolved
- **#98 / #101 — VIA:** #101 merged; #98 remains closed.
- **#97 / #106 — taxonomy:** both specialist domain additions are integrated; preserve separate domain identities within the shared taxonomy.
- **#97 / #108 — HES navigation:** #97 and #108 are merged; current HES index retains both specialist cross-links.
- **#102 / #108 — repository map:** both robotics and EDPA entries are integrated.
- **#99 / #102 — processing engines:** the common processing contract and robotics specialization are integrated. Robotics remains domain-specific and must not become a competing universal engine registry.
- **Root README:** #105 and #108 are integrated; #107 remains pending. Preserve all current navigation links when adding the science-atlas entry.

### Remaining
- **#95 root README:** port its independent commercial-readiness navigation change without replacing current main content.
- **#107 root README:** add the science-atlas link to the current navigation line; do not restore an older README snapshot.
- **#7 archive identity:** reconcile the reported `EKTA-CON-000008` collision through evidence-backed mapping; never renumber or silently overwrite an accepted canonical record.
- **Security administration:** branch-protection and alert-system status remain BLOCKED where the connected GitHub integration lacks administrative read/write permissions.

## 6. Specialist integration contract

Every workstream must publish:
1. Stable identity, owner, canonical path and lifecycle status.
2. Scope, explicit exclusions and non-goals.
3. Shared authorities reused and bounded specialist ownership.
4. Typed inputs, outputs, events and interfaces.
5. Dependencies with minimum compatible revisions.
6. Source register, test evidence, exact commit and unresolved limitations.
7. Taxonomy, canonical-concept and cross-domain crosswalks.
8. Maturity distinctions: PROPOSED, RESEARCHED, IMPLEMENTED, VERIFIED, VALIDATED, NOT_RUN and BLOCKED.

## 7. Merge acceptance gates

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

The shared integration foundations and major specialist atlases are merged. Remaining work is bounded to commercial-readiness reconciliation, science-atlas final validation, coordination metadata validation and the blocked archive intake.

Repository-wide coherence remains **IN PROGRESS**. No claim of complete corpus coverage, production readiness or complete security validation is made.

## 10. Evidence snapshot

- Main revision inspected: `7159ec14ac51b6565bc111c7fda3caed1712ccdd`.
- Merged PRs in this integration wave: #93, #94, #95, #96, #97, #99, #100, #101, #102, #103, #104, #105, #106, #108, #111.
- Open PRs: #7, #107, #109.
- Closed, not merged duplicate candidate: #98; preserve its history and do not reintroduce its VIA content.
- Mainline CI after #108 passed on run `48708100538`; #95 then merged cleanly onto the same mainline.
- Previous exact-head CI for #95 and #107 passed before their mainline reconciliation. Re-run after reconciliation.
- This document is a coordination projection; individual subsystem specifications and canonical registries remain authoritative.
