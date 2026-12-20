# EKTA Repository Audit & Remediation Execution Plan — 2026-12-20

**Status:** EXECUTION BASELINE  
**Authority:** additive audit plan; does not override approved architecture, governance, schemas or subsystem ownership.

## Mission

Convert the repository into a measurable, traceable and integrated engineering ecosystem. Work is organized as parallel workstreams with explicit dependencies and evidence gates. Parallel means independent work packages may proceed concurrently; shared canonical files and registries are serialized to avoid write races.

## Workstreams

| ID | Workstream | Primary outputs | Depends on | Exit condition |
|---|---|---|---|---|
| A0 | Baseline and repository census | exact SHA/tree census, PR/branch snapshot | none | reproducible baseline |
| A1 | Byte integrity and assets | SHA-256 manifest, duplicate blobs, LFS/gitlink/symlink report | A0 | 100% tracked blob coverage or explicit failures |
| A2 | Structural inventory | path catalog, file-kind and directory map | A0 | all tracked paths classified |
| A3 | Semantic quality | duplicate candidates, incomplete/stale/low-information records | A2 | reviewable findings with evidence |
| A4 | Canonical integrity | ID, schema, link, source and relationship checks | A0 | unresolved references enumerated |
| A5 | Architecture integration | subsystem ownership and typed integration graph | A2,A4 | every critical edge has contract and owner |
| A6 | Runtime and tooling | search, graph, validators, API, UI, CLI coverage | A0,A4 | measured tests and honest coverage |
| A7 | Research and provenance | sources, claims, versions, rights and evidence | A2,A4 | claims trace to acceptable evidence |
| A8 | Productization | user flows, install, offline, release, support | A5,A6,A7 | reproducible user-facing release path |
| A9 | Continuity and security | backup/restore, clean-clone recovery, threat model, license | A1,A6,A7 | drills and reviews pass |
| A10 | PR/branch reconciliation | stale branch disposition, conflict fixes, exact-head CI | A0,A4,A5 | reviewed merge or documented blocker |
| A11 | Final acceptance | dashboards, residual risk and handoff | all | no hidden or unowned work |

## Priority order

- **P0 — integrity and safety:** exact baseline, byte census, secret/credential handling, licensing, stable IDs, source integrity, CI correctness.
- **P1 — canonical coherence:** deduplication review, reference resolution, source/evidence coverage, subsystem ownership and integration graph.
- **P2 — execution:** test gaps, runtime coverage, search/graph coverage, adapters and end-to-end flows.
- **P3 — product maturity:** UX, offline distribution, packaging, recovery, release and operator documentation.
- **P4 — expansion:** new research and feature work only after the above foundations are measurable.

## Parallel execution rules

1. Read-only discovery and independent reports can run in parallel.
2. Writes to the same canonical registry, schema, manifest or README must be serialized.
3. Each workstream gets a branch or isolated commit series; no direct force-push to main.
4. Branches must be based on current main before PR creation; rebase/port only after inspecting exact diffs.
5. Never merge an unreviewed PR or a PR with pending/failed required checks.
6. Never mark a workstream complete from a plan, source file presence or green unrelated CI.
7. Record exact SHA, workflow run URL, artifact link, command, environment and result.
8. If external credentials, device access, physical equipment, rights approval or owner decision is missing, mark BLOCKED with a concrete unblock condition. Do not fabricate completion.
9. Preserve third-party boundaries and existing subsystem ownership.
10. Do not use blanket force merge, blind cherry-pick or broad deletion to resolve conflicts.

## Work package template

Every package must record:
- ID, title, owner, branch, base SHA and target paths;
- problem statement and scope exclusions;
- source files and dependency edges;
- acceptance criteria and threat/license notes;
- implementation/test commands;
- exact commit SHA and CI run IDs;
- artifacts and evidence references;
- unresolved risks and blockers;
- disposition: GREEN / PARTIAL / NOT RUN / BLOCKED / FAILED.

## Completion definition

A package is complete only if the acceptance criteria are met and evidence is attached. A PR is complete only after latest-main reconciliation, exact-head required checks, review, successful merge and post-merge verification. If review/approval is required from the repository owner, it remains awaiting owner review; no assistant can truthfully self-certify that human approval.

## Next execution sequence

1. Capture live main and complete recursive Git tree.
2. Run byte census and asset classification.
3. Reconcile all open PRs and active branches with current main.
4. Map all existing validators/tests/workflows and identify uncovered namespaces.
5. Build canonical integration map and dependency edges.
6. Generate duplicate/conflict/incomplete/source-quality reports.
7. Open focused PRs per coherent workstream; do not create one oversized unreviewable PR.
8. Run exact-head CI, fix failures, rebase and repeat.
9. Merge only after required checks and review.
10. Run post-merge census and close the ledger with exact evidence.


## Execution checkpoint — 2026-12-20

### A0/A1 evidence

- Recursive tree captured from main: 2,285 entries, not truncated.
- Recursive tree captured from the PR checkout merge ref: 2,292 entries, not truncated.
- Byte census workflow run: [50615029984](https://github.com/metsam-mastem/EKTA/actions/runs/50615029984), SUCCESS.
- Tested checkout commit: `549ed5fa23923a55d23c5f82c0856f77c205821a`.
- Tracked blobs: 1,950; successful reads: 1,950; failures: 0.
- Total tracked blob bytes: 9,419,717.
- Gitlinks: 2; symlinks: 0; LFS pointers: 0.
- Exact duplicate groups: 2 (4 paths total), pending semantic/context review.
- Artifact uploaded: 338,749 bytes; artifact digest recorded by GitHub as `sha256:3eb3ab1ed762152c8488b06a45f9cfa8a09e7884d84277e35be9ab636cc5afdb`.

### Disposition

- A0: PARTIAL — recursive tree and exact PR checkout census captured; full PR/branch state reconciliation remains open.
- A1: GREEN for tracked blobs in the tested checkout; external LFS payload and gitlink submodule contents are outside the script's stated scope.
- A2: PARTIAL — structural inventory exists at tree level; full semantic classification remains.
- A3/A4/A5/A6/A7/A8/A9/A10/A11: NOT COMPLETE; execute only with evidence and preserve existing subsystem authorities.

The byte-census result is not a claim that semantic duplicates are safe to remove, that the two gitlinks' contents were scanned, or that all repository PRs/branches are reconciled.
