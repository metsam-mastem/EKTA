# EKTA Integration Coordination Baseline — 2026-12-11

**Document ID:** EKTA-ORCH-COORD-2026-12-11  
**Revision:** 0.2.0  
**Status:** ACTIVE COORDINATION SNAPSHOT — refresh before each merge decision  
**Repository:** `metsam-mastem/EKTA`  
**Inspected main:** `5d81505216996f6a2f2e46d3d20f1f0e44850c1f`

## 1. Integration objective

EKTA is one governed engineering knowledge environment with multiple specialist domains and independently scoped implementations. Parallel work is permitted; competing canonical authorities are not.

The goal is semantic and operational coherence, not forced consolidation of specialist projects. Each domain keeps bounded ownership while reusing shared taxonomy, identity, provenance, evidence, graph, processing, agent, security and verification contracts.

This document is a coordination projection. Existing canonical schemas, taxonomies, subsystem contracts and accepted decisions remain authoritative.

## 2. Canonical authority map

| Concern | Canonical authority | Integration rule |
|---|---|---|
| Classification | `taxonomy/territories.yml`, `domains.yml`, `layers.yml`, `knowledge-types.yml`, `relations.yml` | Preserve orthogonal axes and stable IDs; no parallel master taxonomy. |
| Canonical knowledge | `encyclopedia/` and specialist canonical record families | One stable identity per concept; specialist atlases cross-reference canonical records. |
| Evidence and provenance | `research/`, `references/`, claim/source/evidence contracts | Material claims require source, version/context, provenance and maturity. |
| Graph and search | `runtime/ekta_runtime/graph.py`, `search.py`, `maps/` | Projections disclose actual coverage and remain rebuildable. |
| Processing engines | `schemas/processing-engine.schema.json`, `orchestration/processing-engines.yml`, `runtime/ekta_runtime/processing.py` | Shared registry/planner is canonical; specialist catalogs extend it. |
| Agent identity and lifecycle | `orchestration/agents.yml`, `schemas/agent-profile.schema.json`, `docs/AGENT_ECOSYSTEM/` | Registration is not availability, authorization or execution. |
| Orchestration | `orchestration/` and existing plugin/workflow contracts | Dependencies are explicit; execution is policy-gated and fail-closed. |
| Projects and implementations | `projects/`, `runtime/`, `integrations/` | Keep subsystem ownership local; connect through typed interfaces and crosswalks. |
| Verification | `tools/`, `tests/`, `.github/workflows/` | Evidence is scoped to exact commit, environment and executed checks. |

## 3. Merged integration baseline

The following PRs are recorded as merged into mainline and are the current shared baseline:

| PR | Integrated scope |
|---|---|
| #93 | Engineering Fabric integration-contract foundation |
| #94 | CI security hardening and evidence-scoped adversarial assessment |
| #96 | Universal Engineering & Intelligence Laboratory (UEIL) |
| #97 | Smart Home & Building Automation specialization |
| #99 | Common processing-engine registry and plan-only pipeline planner |
| #100 | Knowledge Intelligence architecture: graph, vector, forest and interpretation contracts |
| #101 | Vision Intelligence Agent foundation; canonical VIA change |
| #102 | Robotics & Intelligent Manufacturing Factory |
| #103 | Computational Intelligence Atlas |
| #104 | Knowledge Library, Lexicon and Reference system |
| #105 | Creative Arts & Engineering Atlas (CAEA), integrated through stacked history |
| #106 | Identity, Biometrics and Defensive Security Atlas |
| #108 | Electronics, Digital Logic & Processor Engineering Atlas (EDPA) |
| #111 | Engineering Guide Agent and specialist-team operating model |

PR #98 is CLOSED / NOT MERGED as a duplicate candidate superseded by #101. PR #110 is CLOSED / NOT MERGED as superseded by #111. Neither should be reintroduced.

## 4. Current open work and integration disposition

Snapshot from GitHub on 2026-12-11. Re-fetch the exact head, base and checks before any further merge.

| PR | Scope | Disposition |
|---|---|---|
| #7 | Concept-series archive intake | **BLOCKED**: incomplete transfer, provenance/license review, and canonical ID collision for `EKTA-CON-000008`. Do not merge until the source archive is fully reconciled and validated. |
| #95 | Commercial adjudication and remediation | **SUPERSEDED BY #112**: original branch is stale/diverged; commercial artifacts and a current-mainline reconciliation addendum are carried by #112. |
| #107 | Scientific & Engineering Systems Atlas | **SUPERSEDED BY #113**: original branch is stale and has outdated PR #99/#100 references; current-mainline crosswalk and navigation are carried by #113. |
| #109 | Earlier coordination snapshot | **SUPERSEDED BY #114**: prior snapshot referenced an obsolete main SHA and PR state. |
| #112 | Commercial adjudication current-mainline reconciliation | Open; current-mainline branch; exact-head EKTA validation pending at snapshot. |
| #113 | Scientific & Engineering Atlas current-mainline reconciliation | Open; current-mainline branch; exact-head EKTA validation pending at snapshot. |
| #114 | This coordination refresh | Open; documentation-only; exact-head validation pending. |

## 5. Confirmed collision and duplication register

### Resolved in merged history
- #97 / #106 taxonomy edits are integrated into current mainline.
- #97 / #108 HES navigation overlap is integrated; EDPA is additive and preserves HES specialization.
- #102 / #108 repository-map overlap is integrated; robotics and EDPA entries coexist.
- #98 / #101 duplicate VIA paths were resolved by merging #101 only.
- #99 / #102 processing-engine ownership is resolved by treating robotics engines as a domain specialization of the shared processing contract.
- #110 / #111 shared Engineering Guide file is resolved by merging #111, which carries the v0.2.0 guide and team operating model.
- #105's stacked CAEA content is present in mainline; its PR is recorded as merged.

### Remaining coordination gates
- #7 requires stable-ID reassignment after checking canonical concept ownership, complete source transfer, hashes, provenance, license and schema validation.
- #112 and #113 must pass exact-head CI before merge.
- Root README and shared navigation paths must be serialized; avoid creating parallel competing edits.
- #108's PR-head validation was observed running during the merge window; verify the final workflow conclusion separately before marking post-merge validation PASS.
- Repository branch protection and GitHub security-alert coverage remain unverified; PR #94's CI hardening does not establish those administrative controls.

## 6. Integration sequence

1. **Security baseline:** verify PR #94 merge commit and exact-head checks; separately inspect branch protection, code scanning, secret scanning and dependency alerts.
2. **Commercial evidence:** merge #112 only after its CI and CSV/report integrity checks pass; preserve the NO-GO for public SaaS/GA until all release gates have evidence.
3. **Scientific atlas:** merge #113 only after CI passes; retain its role as a coverage/navigation layer, not a second taxonomy, registry or lab runtime.
4. **Coordination metadata:** merge #114 after validating its current snapshot against live PR state.
5. **Archive intake:** keep #7 blocked until identifier, completeness, hash, provenance, licensing and schema gates pass.

This order is a review sequence, not a substitute for exact-head verification.

## 7. Mandatory merge gates

- [ ] Current base and exact head SHAs recorded.
- [ ] Scope, exclusions and canonical authorities explicit.
- [ ] No duplicate IDs, taxonomies, registries, graph stores or execution authorities.
- [ ] Shared-file changes reconciled against current main.
- [ ] Schemas, taxonomy, identifiers, relationships, sources and links validated where applicable.
- [ ] Required unit/integration tests and GitHub Actions pass on exact head.
- [ ] Security, privacy, safety, license and supply-chain boundaries reviewed where applicable.
- [ ] Documentation distinguishes proposed, implemented, tested and validated behavior.
- [ ] No unrelated files are deleted, renamed or silently rewritten.
- [ ] Owner approval is recorded for owner-gated governance and canonical decisions.

Use execution states `PASS`, `FAIL`, `NOT RUN` and `BLOCKED`. A PR being open, draft-free or mergeable is not proof of correctness.

## 8. Parallel development rules

1. Parallelize isolated research and specialist implementation; serialize writes to shared taxonomy, root navigation, registries and canonical maps.
2. One canonical owner per shared capability. Specialist domains publish adapters, extensions and crosswalks.
3. Add before replacing. Preserve IDs, provenance, source history and accepted records.
4. A proposal is not a dependency until the consumer records the contract and minimum revision.
5. A catalog entry is not an implemented engine; a schema is not a running service; simulation is not physical validation.
6. Generated inventories, graph exports, search indexes and vector indexes record generator and source revision and are reproducible.
7. Cross-domain relationships are typed, provenance-backed and reviewable.
8. Validate dependency cycles, duplicate ownership, incompatible contracts and unresolved references before declaring repository-wide coherence.

## 9. Current determination

Mainline contains the shared integration foundations and multiple specialist domains. Current reconciliation work is focused on the stale commercial and scientific-atlas branches, coordination snapshot freshness, and the blocked archive intake.

Repository-wide coherence remains **IN PROGRESS**. No claim of exhaustive knowledge coverage, production readiness, complete security validation or universal runtime implementation is made.
