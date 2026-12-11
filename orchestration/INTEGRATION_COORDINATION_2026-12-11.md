# EKTA Integration Coordination Baseline — 2026-12-11

**Document ID:** EKTA-ORCH-COORD-2026-12-11  
**Status:** PROPOSED — coordination baseline; owner review required  
**Repository:** `metsam-mastem/EKTA`  
**Inspected base:** `main@d66c1d5129df14901922e8f5433568971f2fe44d`  
**Purpose:** coordinate parallel engineering, science, knowledge, and product work without merging distinct scopes or creating competing canonical authorities.

## 1. Decision objective

EKTA is one governed engineering knowledge environment with multiple specialist domains and independently scoped implementation workstreams. Parallel development is allowed; parallel creation of competing sources of truth is not.

The target is **semantic and operational coherence**, not a monolithic project folder and not forced consolidation of every specialist project into one implementation.

The repository remains the canonical record. Existing subsystem contracts, taxonomies, schemas, source records, implementations, tests, and decisions retain their established authority. This document adds a coordination view; it does not supersede them.

## 2. Current architecture authorities

| Concern | Existing authority | Integration rule |
|---|---|---|
| Product workspaces | `DISCOVERY`, `ENCYCLOPEDIA`, `DECISION LAB`, `EXECUTION LAB` in `README.md` and `docs/UNIFIED_ARCHITECTURE.md` | All workstreams map outputs to one or more workspaces. |
| Classification | `taxonomy/territories.yml`, `domains.yml`, `layers.yml`, `knowledge-types.yml`, `relations.yml` | Preserve orthogonal axes and existing IDs; no parallel master taxonomy. |
| Canonical concepts | `encyclopedia/concepts/` and specialist canonical record families | One stable identity per concept; specialist documents cross-reference canonical records. |
| Evidence and provenance | `research/`, `references/`, claim/source/evidence contracts | Every material claim has source, version/context, provenance and maturity state. |
| Knowledge graph | `runtime/ekta_runtime/graph.py`, `maps/`, concept relation contracts | Graph is a typed projection over declared sources, not an assumed complete repository graph. |
| Search | `runtime/ekta_runtime/search.py` and `docs/REPOSITORY_COVERAGE.md` | Publish actual indexed roots; do not call selective indexing repository-wide. |
| Processing engines | Existing runtime and subsystem-specific engine contracts; proposed common catalog in PR #99 | A domain catalog may specialize a shared contract; it must not silently become a second universal engine registry. |
| Agents and orchestration | Existing agent/plugin/workflow contracts and `orchestration/` | Registration is not authorization. Execution remains policy-gated and fail-closed. |
| Projects and implementations | `projects/`, `runtime/`, `integrations/` | Keep subsystem-local ownership; connect through stable IDs, schemas and crosswalks. |
| Verification | `tools/`, `tests/`, `.github/workflows/` | Evidence is scoped to the exact commit, environment and executed checks. |

## 3. Integration model

Every specialist workstream must publish a compact integration contract:

1. **Identity:** stable workstream/project ID, owner, canonical path and lifecycle status.
2. **Scope:** problem, included capabilities, explicit exclusions and non-goals.
3. **Authority:** which existing registries, schemas, runtimes and services it reuses.
4. **Inputs/outputs:** typed data, events, artifacts and interfaces.
5. **Dependencies:** upstream workstream IDs and minimum compatible revisions.
6. **Evidence:** source register, tests, CI run IDs, exact commit and unresolved limitations.
7. **Crosswalk:** links to relevant taxonomy IDs, canonical concepts, other specialist domains and product workspaces.
8. **Maturity:** distinguish proposed, researched, implemented, verified and validated states.

A specialist domain can own its knowledge model and implementation details within its boundary. Cross-domain identity, taxonomy, evidence, provenance, approval and canonical promotion remain governed by their existing EKTA authorities.

## 4. Active pull-request coordination snapshot

Snapshot captured from GitHub on 2026-12-11. These are observed PR states, not merge approvals. Re-fetch each PR, branch head, base and checks before acting because the snapshot can become stale.

| PR | Workstream | Primary responsibility | Coordination condition |
|---|---|---|---|
| #93 | Engineering Fabric | Cross-subsystem participant/integration contract | Draft proposal. Reconcile with existing Unified Architecture and current modular-monolith boundaries; do not make other PRs depend on it until approved. Its recorded base differs from current inspected main and must be refreshed. |
| #94 | Security hardening | CI permissions, checkout credentials, timeouts, dependency audit | Review CI behavior and security findings; require exact-head checks before merge. |
| #95 | Commercial adjudication | Release/readiness evidence and remediation | Keep commercial readiness claims separate from technical implementation maturity. |
| #97 | Smart building automation | HES specialist domain and taxonomy mapping | Shared-path collision with #108; taxonomy-domain collision with #106. Serialize integration. |
| #98 | Vision Intelligence Agent | VIA subsystem foundation | Same 15 changed paths as #101. Treat as a duplicate candidate; compare full diffs and checks before selecting one canonical PR. |
| #99 | Processing engine registry | Common processing capability contract and plan-only pipeline planner | Candidate common engine contract. Define how domain-specific engine catalogs conform without duplicating authority. |
| #100 | Knowledge Intelligence | Graph/vector/forest and interpretation architecture | Keep graph/vector/forest indexes as rebuildable projections; canonical records remain Git-backed. Align with existing graph/search and #93 only if approved. |
| #101 | Vision Intelligence Agent v2 | VIA subsystem foundation | Same 15 changed paths as #98, with small content deltas and a later head. Compare file-by-file; do not merge both. |
| #102 | Robotics and intelligent manufacturing | RIMF atlas, bounded kinematics and specialist engine catalog | Map specialist engines to the common processing contract in #99; preserve physical actuation and machine-operation restrictions. |
| #103 | Computational intelligence atlas | Simulation, digital twins, agents, workflows and automata knowledge | Crosswalk to existing agent, workflow, graph, processing and hardware-digital-twin authorities; avoid introducing parallel registries. |
| #104 | Knowledge library | Asset inventory, lexicon, glossary and reference architecture | Reconcile with existing taxonomy, encyclopedia, research and references. Inventory is not semantic validation of every asset. |
| #105 | Creative Arts & Engineering Atlas | Arts, practice, materials, theory and mathematics-in-art | Map as a specialist knowledge domain; cross-link existing craft, print, design and engineering records rather than duplicating them. |
| #106 | Identity, biometrics and defensive security | Specialist atlas and safety/privacy controls | Coordinate taxonomy edits with #97; preserve purpose limitation, privacy and non-inference safeguards. |
| #107 | Scientific & Engineering Systems Atlas | Cross-domain coverage and laboratory navigation | Navigation/crosswalk layer, not a second taxonomy, lab runtime or engine registry. Its own description references #97–#100; validate those dependencies before merge. |
| #108 | Electronics, Digital Logic & Processor Atlas | Electronics and computing foundations | Shared HES index path with #97; cross-link existing Semiconductor Atlas, EID, HES and PESA instead of replacing their ownership. |

### 4.1 Observed file-level collisions

The following collisions were confirmed from the changed-file lists:

- **#98 and #101:** identical set of 15 paths under `projects/vision-intelligence-agent/`, plus `projects/README.md` and `docs/REPOSITORY_INTEGRATION_MAP.yml`. This is a duplicate-PR condition, not two independent features.
- **#97 and #108:** both modify `docs/HARDWARE_ENGINEERING/README.md`.
- **#97 and #106:** both modify `taxonomy/domains.yml`.
- **Root README:** #93, #95, #102, #105 and #107 all modify `README.md`; their changes must be integrated serially or through a single conflict-resolved integration branch.
- **HES documentation:** #97 and #108 both touch the same HES navigation surface; #108 also changes `docs/REPOSITORY_MAP.md`, while #102 changes that same repository map.
- **Common engine semantics:** #99 defines a processing-engine registry; #102 defines a robotics engine registry. These are not a proven file conflict, but they require a schema/ownership crosswalk before both are treated as canonical.

Do not resolve these collisions by choosing the newest PR number alone. Compare complete diffs, source evidence, base revisions, CI and acceptance criteria.

## 5. Recommended integration sequence

This sequence is a review order, not authorization to merge.

### Wave 0 — Establish a consistent baseline

- Refresh every PR against the current `main` head.
- Record exact PR head/base SHAs and required CI results.
- Resolve the #98/#101 VIA duplicate candidate to one canonical change set.
- Agree on a shared-file serialization plan for `README.md`, HES indexes, `taxonomy/domains.yml` and repository maps.
- Preserve all open PRs and their history; do not close or rewrite them without owner authorization.

### Wave 1 — Cross-cutting controls

- Review #94 security hardening and its CI evidence.
- Review #93 Engineering Fabric as a proposal against existing architecture. Accept it only if it reduces integration ambiguity without creating a competing registry or service.
- Review #95 commercial adjudication independently from implementation work.

### Wave 2 — Shared knowledge and processing contracts

- Review #99 processing contract and its tests.
- Review #100 graph/vector/forest architecture against the existing graph and search implementation.
- Review #104 knowledge-library schemas and inventory against existing source, concept and reference contracts.
- Establish explicit ownership and crosswalks before domain workstreams consume these proposals.

### Wave 3 — Specialist domain integration

- Resolve #97/#106 taxonomy edits and #97/#108 HES navigation collisions.
- Integrate #102 robotics engine definitions against the approved common processing contract.
- Review #103 computational intelligence crosswalks against existing agent/workflow authorities.
- Review #105 creative arts and #108 electronics/processor atlases against existing specialist records.
- Select and validate one VIA PR from #98/#101.

### Wave 4 — Cross-domain navigation and coverage

- Review #107 after its referenced specialist foundations are either merged or explicitly marked proposed.
- Update the repository integration map, domain relationship maps and coverage contract only after actual accepted paths and implemented indexing/graph behavior are verified.
- Rebuild generated inventories and indexes from the resulting exact main revision.

## 6. Required merge and integration gates

A PR is eligible for integration only when all applicable checks are satisfied:

- [ ] Base branch is current and the exact head is recorded.
- [ ] Scope, exclusions and affected canonical authorities are explicit.
- [ ] No duplicate concept IDs, taxonomy authorities, engine registries or graph stores are introduced.
- [ ] Shared-file collisions are resolved against the current base.
- [ ] Schemas parse and validate against their declared dialect.
- [ ] Taxonomy, ID, relationship, source and link validators pass.
- [ ] Unit/integration tests and required CI pass on the exact head.
- [ ] Security, privacy, safety, license and supply-chain boundaries are reviewed where applicable.
- [ ] Documentation distinguishes proposed, implemented, tested and validated behavior.
- [ ] No unrelated files are deleted, renamed or silently rewritten.
- [ ] Owner approval is recorded for governance, canonical taxonomy, licensing and other owner-gated changes.

Evidence states are `PASS`, `FAIL`, `NOT RUN` and `BLOCKED`. A PR being open, mergeable or draft-free does not establish that its tests passed or that its architecture was approved.

## 7. Operating rules for parallel development

1. **Parallelize isolated work, serialize shared authorities.** Research and specialist documentation can proceed in parallel; shared taxonomy, root navigation, registries and canonical maps require coordinated writes.
2. **One canonical owner per shared capability.** Other domains publish adapters, extensions or crosswalks, not competing sources of truth.
3. **Add before replacing.** Preserve existing files, IDs, provenance and history. Replacements require a reviewed migration and successor mapping.
4. **No implicit dependency.** A proposal is not a dependency until the consuming workstream records the contract and minimum version/revision.
5. **No status inflation.** A catalog entry is not an implemented engine; a schema is not a running service; a simulation is not physical validation; a source link is not proof.
6. **Generated data is derived.** Inventories, search indexes, vector indexes, graph exports and dashboards must record generator and source revision and be reproducible.
7. **Cross-domain traceability is mandatory.** Each specialist output links to its taxonomy IDs, canonical concepts, evidence, interfaces, tests and affected workspaces.
8. **Review integration as a graph.** Validate dependencies, cycles, duplicate ownership, incompatible contracts and unresolved edges before declaring the system coherent.

## 8. Completion criteria for EKTA-wide coherence

EKTA can be described as integrated only when there is evidence that:

- every active workstream has a canonical identity, owner, status, scope and dependency record;
- every specialist domain maps to the existing taxonomy without creating a parallel classification system;
- shared capabilities have one authoritative contract and explicit extension points;
- knowledge records and specialist documents are discoverable through declared search/graph coverage;
- cross-domain relationships are typed, provenance-backed and reviewable;
- each implementation has a traceable path from requirement to design, source, test and verification evidence;
- open work, blocked work, proposals and validated capabilities are distinguishable in one current status view.

**Current determination:** integration architecture exists, but this snapshot shows unresolved parallel-PR duplication, shared-file collisions, stale orchestration metadata and cross-workstream contract questions. Therefore repository-wide coherence is **IN PROGRESS**, not PASS.

## 9. Source snapshot

- Main revision inspected: `d66c1d5129df14901922e8f5433568971f2fe44d`
- Existing architecture: `docs/UNIFIED_ARCHITECTURE.md`
- Existing repository map: `docs/REPOSITORY_INTEGRATION_MAP.yml`
- Existing coverage contract: `docs/REPOSITORY_COVERAGE.md`
- Existing workstream registry: `orchestration/WORKSTREAMS.yml` (version 1.1.0; last recorded update 2026-12-02)
- PR metadata and changed-file lists: GitHub REST pull request records #93–#108, excluding merged PR #96.

This coordination baseline is an additive review artifact. It does not merge, close, rebase, retarget or modify any existing pull request, branch, project or canonical registry.
