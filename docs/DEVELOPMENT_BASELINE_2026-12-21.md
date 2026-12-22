# EKTA Development Baseline & Next Sprint — 2026-12-21

**Record:** EKTA-DEV-BASELINE-2026-12-21  
**Baseline branch:** `main`  
**Baseline tree SHA:** `fce7c1399a0f50ab28afd0d680fe3a679ab445ec`  
**Observed:** 2026-12-21  
**Status:** RESEARCHED — planning baseline; not a completion claim

## 1. Purpose

This record converts a live repository inspection into a bounded development sequence. It is a planning and coordination artifact, not a replacement for the project charter, Unified Architecture, PROMETHEUS, PMCS/UPDS, subsystem roadmaps, or existing registries.

The governing rule remains: extend canonical owners, preserve existing work, and do not create a parallel registry, graph, memory store, runtime, scheduler, agent framework, or workflow engine.

## 2. Baseline snapshot

| Measure | Observed value | Interpretation |
|---|---:|---|
| Repository | `metsam-mastem/EKTA` | Public GitHub repository |
| Default branch | `main` | Current baseline |
| Recursive tree entries | 2,612 | GitHub tree response; not truncated |
| Repository size | 9,080 KB | GitHub repository metadata snapshot |
| Open issues | 14 | Requires current issue-level triage |
| Open pull requests | 4 | Must be preserved and assessed independently |
| Mainline language metadata | Python | Not a complete language inventory |
| License metadata | Apache-2.0 | Does not override third-party/content rights |
| Latest repository push observed | 2026-12-20 19:17:38 UTC | Metadata snapshot |

This snapshot is time-bound. Recompute it before making merge, release, deletion, or completion decisions.

## 3. Active pull-request queue observed

The following PRs were open at inspection time. This list is a snapshot, not an instruction to merge.

| PR | Subject | Branch | Initial disposition |
|---|---|---|---|
| [#370](https://github.com/metsam-mastem/EKTA/pull/370) | HMSI manual HDD scratch instrument documentation | `feat/hdd-manual-scratch-instrument` | Review technical accuracy, safety boundaries, evidence and links |
| [#369](https://github.com/metsam-mastem/EKTA/pull/369) | QRX universal matrix and visual encoding foundation | `feat/ekta-qrx-universal-matrix-workbench` | Keep draft until schema, threat model, decoder/encoder scope and tests are clear |
| [#337](https://github.com/metsam-mastem/EKTA/pull/337) | Poetic Engineering cross-domain meaning atlas and evaluator | `feat/poetic-engineering-atlas-v0.1` | Check ownership and overlap with language/semantic/evaluation systems |
| [#321](https://github.com/metsam-mastem/EKTA/pull/321) | EMEW Android engineering workstation integration | `integrate/emew-mainline-v2-20261219` | Review integration against current main, Android build evidence and preservation constraints |

Before any disposition: fetch the exact PR head, compare it with current main, inspect changed paths and review comments, run exact-head CI, and check subsystem ownership. Do not infer readiness from a closed/merged historical PR or a title.

## 4. Development priorities

### P0 — Establish a trustworthy current state

1. Reconcile all open PRs against the latest mainline; preserve active branches and unique work.
2. Run the repository's canonical validators and CI on the exact candidate heads.
3. Refresh the issue inventory and map each issue to a canonical owner, evidence, blocker and closure test.
4. Reconcile the latest repository-intelligence / byte-census audit with current main; do not treat a historical inventory as current.
5. Produce one evidence-backed list of broken links, schema failures, duplicate candidates, unresolved references and untested runtime claims. Never auto-delete semantic duplicates.

**Exit evidence:** exact commit SHAs, PR/issue dispositions, CI run URLs, validator outputs, and a no-unintended-deletion/rename check.

### P1 — Make the existing runtime measurable

1. Define a reproducible repository coverage denominator for tracked files, canonical records, schemas, tests, graph nodes/edges and source records.
2. Measure search and graph coverage against that denominator; report exclusions and unresolved records.
3. Add regression fixtures for stable IDs, relation integrity, source provenance and generated projections.
4. Benchmark graph generation and retrieval with fixed datasets and recorded hardware/software context.
5. Keep generated indexes rebuildable; canonical knowledge remains Git-native.

**Exit evidence:** reproducible reports bound to a commit, deterministic validator results, and benchmark methodology plus raw results.

### P1 — Deliver one end-to-end vertical slice

Choose one bounded user journey from existing capabilities rather than starting another platform-wide abstraction. Recommended candidate: **source/capture → canonical record → typed relation → local search/graph → reviewed decision → executable verification evidence**.

Use existing UCM, Knowledge Intelligence, EID, repository facade, schemas, graph, orchestration and workbench owners. The vertical slice must demonstrate real data movement and failure behavior, not merely cross-links between documents.

**Exit evidence:** executable implementation, contract tests, negative/security tests, local/offline test instructions, exact CI evidence, and a user-visible walkthrough.

### P2 — Improve delivery and independence

1. Verify clean-room installation and offline dependency closure per supported platform.
2. Exercise backup/restore and repository recovery, recording measured RPO/RTO.
3. Audit authorization boundaries and deny-by-default behavior before network exposure.
4. Add artifact provenance, licensing and redistribution checks to build/release workflows.
5. Keep hardware, physical prototypes, external model execution and specialist claims marked NOT RUN until empirically tested.

## 5. Architecture guardrails

- **Canonical knowledge:** taxonomy, encyclopedia, source/provenance, schemas and approved decisions remain authoritative.
- **Derived views:** search indexes, vector indexes, graph exports, dashboards and caches are rebuildable projections.
- **Capability ownership:** extend existing subsystem owners; use adapters and explicit contracts for integration.
- **Agent execution:** agents plan and propose through governed orchestration; permissions, side effects, resource use and external processing require explicit policy.
- **Local-first:** offline operation is a separately tested mode, not an inference from source availability.
- **Evidence:** distinguish PROPOSED, RESEARCHED, VERIFIED, IMPLEMENTED, VALIDATED, NOT RUN, BLOCKED and DEPRECATED.
- **Preservation:** no bulk cleanup, history rewriting, branch deletion, ID recycling or third-party vendoring as part of this plan.

## 6. Sprint board

| Work item | Priority | Owner to resolve | Acceptance condition | Status |
|---|---|---|---|---|
| PR queue reconciliation | P0 | Repository maintainers + subsystem owners | Four open PRs individually reviewed against current main and exact-head CI | NOT RUN |
| Issue triage | P0 | Canonical subsystem owners | All 14 open issues mapped to owner, evidence, blocker and closure test | NOT RUN |
| Repository coverage baseline | P1 | Repository intelligence / graph owners | Commit-bound denominator and machine-readable report | NOT RUN |
| Search/graph regression suite | P1 | Knowledge Intelligence / graph owners | Deterministic fixtures and measured coverage | NOT RUN |
| End-to-end knowledge-to-verification slice | P1 | Existing runtime/workbench owners | Real executable path with positive and negative tests | NOT RUN |
| Offline clean-room verification | P2 | Runtime/release owners | Network-disabled install and test evidence per platform | NOT RUN |
| Recovery drill | P2 | Continuity/runtime owners | Restore evidence and measured RPO/RTO | NOT RUN |

No completion percentage is assigned: the work items have not been executed or measured in this baseline.

## 7. Definition of done for repository changes

A change is ready for owner review only when:

- scope, canonical owner, invariants and affected paths are declared;
- existing IDs, schemas and subsystem contracts are preserved or migrated through an approved decision;
- source and license provenance are recorded where relevant;
- applicable validators and tests pass, or limitations are explicitly marked NOT RUN/BLOCKED;
- Markdown links and navigation resolve;
- the diff contains no unexplained deletions, renames, generated noise or secret material;
- the handoff records exact branch, commit, changed paths, test evidence and remaining blockers.

A documentation merge is not proof of runtime capability, product readiness, security certification or physical-world validation.

## 8. Next action

Start with the four active PRs and 14 open issues. Do not launch another broad atlas until the current queue, coverage denominator and one executable vertical slice are evidenced. Keep this baseline as a dated snapshot and append a new dated record rather than silently rewriting historical observations.
