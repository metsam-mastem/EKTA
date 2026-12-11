# EKTA Integration Coordination Baseline — 2026-12-11

**Document ID:** EKTA-ORCH-COORD-2026-12-11  
**Revision:** 0.3.1  
**Status:** ACTIVE COORDINATION SNAPSHOT — refresh before each merge decision  
**Repository:** `metsam-mastem/EKTA`  
**Inspected main:** `16b201f1ac620f8a640941e67b36b3ef0a179642`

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

The following PRs are merged into mainline and are the current shared baseline:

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
| #105 | Creative Arts & Engineering Atlas (CAEA) |
| #106 | Identity, Biometrics and Defensive Security Atlas |
| #108 | Electronics, Digital Logic & Processor Engineering Atlas (EDPA) |
| #109 | Earlier integration coordination snapshot |
| #111 | Engineering Guide Agent and specialist-team operating model |
| #113 | Scientific & Engineering Systems Atlas current-mainline reconciliation |
| #115 | Commercial evidence reconciliation and EV-016 |
| #118 | Refreshed integration coordination snapshot |
| #125 | Processing adapter runtime and provenance result contracts |
| #130 | Bus architecture and interconnect engineering atlas |

PR #98 is CLOSED / NOT MERGED as a duplicate candidate superseded by #101. PR #110 is CLOSED / NOT MERGED as superseded by #111. PR #107 was closed as superseded by #113. PR #112 was closed as superseded by #115. PR #109 and #118 are merged. PR #114 was closed as superseded by #118. PR #124 was closed as superseded by #133. PR #133 is the current workstream-registry refresh.

## 4. Current open work and integration disposition

Snapshot from GitHub on 2026-12-11. Re-fetch exact head, base and checks before any further merge.

| PR | Scope | Disposition |
|---|---|---|
| #7 | Concept-series archive intake | **BLOCKED**: incomplete transfer, provenance/license review, and canonical ID collision for `EKTA-CON-000008`. Do not merge until the source archive is fully reconciled and validated. |
| #133 | Workstream registry and coordination refresh | OPEN / NON-DRAFT. Exact-head CI passed on the recorded head; current-main reconciliation and stale workstream metadata are being applied. |

Current open PR set at this snapshot: #7, #121, #133, #127, #128, #129 and #131. Re-fetch exact heads and checks before any merge.

| #121 | Data graph integrity and identity resolution | OPEN / DRAFT; normalize graph identity consistently and validate quoted relationship parsing. |
| #122 | Earlier semantic validator attempt | CLOSED / NOT MERGED; superseded by #127. |
| #123 | Processing adapter runtime | CLOSED / NOT MERGED; blocked on schema/runtime side-effect agreement. |
| #133 | Workstream registry and coordination refresh | OPEN; validates current orchestration registry and active-PR inventory. |
| #127 | Semantic integration and relationship integrity | OPEN / DRAFT; exact-head CI passed; shared normalization review remains. |
| #128 | Cross-domain reference coverage | OPEN / DRAFT; CI failed on missing class-D security coverage and missing canonical-domain crosswalk. |
| #129 | Reference and Engineering Assurance | OPEN / DRAFT; CI passed but base is a non-main processing-adapter stack. |

## 5. Confirmed collision and duplication register

### Resolved in merged history
- #97 / #106 taxonomy edits are integrated into current mainline.
- #97 / #108 HES navigation overlap is integrated; EDPA is additive and preserves HES specialization.
- #102 / #108 repository-map overlap is integrated; robotics and EDPA entries coexist.
- #98 / #101 duplicate VIA paths were resolved by merging #101 only.
- #99 / #102 processing-engine ownership is resolved by treating robotics engines as a domain specialization of the shared processing contract.
- #110 / #111 shared Engineering Guide file is resolved by merging #111, which carries the v0.2.0 guide and team operating model.
- #105's stacked CAEA content is present in mainline and recorded as merged.
- #107 / #113 science-atlas stale branch is resolved; #113 carries the current-mainline crosswalk and repository-map entry.
- #95 / #112 / #115 commercial-evidence history is resolved; #115 adds current-mainline evidence without changing the NO-GO determination.
- #109 / #118 coordination history is resolved by this refreshed snapshot.

### Remaining coordination gates
- #121 and #127 must share one Unicode/Persian semantic-key implementation; graph, search, analytics and semantic validation must not diverge.
- #123 is closed without merge; replacement #125 is merged with explicit adapter metadata checks, detached output snapshot serialization and descriptive side-effect reporting. Arbitrary custom Python code remains trusted and unsandboxed.
- #128 must complete the class-D and canonical-domain crosswalk gates.
- #129 must be rebased to the current main and schema-tested before merge.
- #131 must rebase after #133 and preserve a single authoritative workstream registry.
- #7 requires complete source transfer, hashes, provenance, licensing, schema/taxonomy validation, relationship resolution and canonical-ID collision reconciliation.
- Branch protection and GitHub code/secret/dependency alert coverage remain unverified where the connected GitHub integration lacks administrative permissions.
- #94 CI hardening does not establish independent runtime security validation or administrative repository controls.
- #115 does not establish market validation, production readiness, tenant isolation, legal rights, deployment/recovery, billing or support readiness.

## 6. Specialist integration contracts

Every workstream must publish:
1. Stable identity, owner, canonical path and lifecycle status.
2. Scope, explicit exclusions and non-goals.
3. Shared authorities reused and bounded specialist ownership.
4. Typed inputs, outputs, events and interfaces.
5. Dependencies with minimum compatible revisions.
6. Source register, test evidence, exact commit and unresolved limitations.
7. Taxonomy, canonical-concept and cross-domain crosswalks.
8. Maturity distinctions: PROPOSED, RESEARCHED, IMPLEMENTED, VERIFIED, VALIDATED, NOT_RUN and BLOCKED.

## 7. Mandatory merge gates

- [ ] Current base and exact head SHAs recorded.
- [ ] Scope, exclusions and canonical authorities explicit.
- [ ] No duplicate IDs, taxonomies, registries, graph stores or execution authorities.
- [ ] Shared-file conflicts resolved against current main.
- [ ] Schemas, taxonomy, identifiers, relationships, sources and links validated where applicable.
- [ ] Required unit/integration tests and GitHub Actions pass on exact head.
- [ ] Security, privacy, safety, license and supply-chain boundaries reviewed where applicable.
- [ ] Documentation distinguishes proposed, implemented, tested and validated behavior.
- [ ] No unrelated paths deleted, renamed or silently rewritten.
- [ ] Owner approval recorded for owner-gated governance and canonical decisions.

Use execution states PASS, FAIL, NOT RUN and BLOCKED. A PR being open, draft-free or mergeable is not proof of correctness.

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

Mainline contains the shared integration foundations, scientific and electronic atlases, bus/interconnect extension, processing adapter runtime, robotics, knowledge, security and commercial reconciliation artifacts. Remaining work is limited to the blocked archive intake and any future evidence-backed gaps discovered by validation.

Repository-wide coherence remains **IN PROGRESS**. No claim of exhaustive knowledge coverage, production readiness, complete security validation or universal runtime implementation is made.
