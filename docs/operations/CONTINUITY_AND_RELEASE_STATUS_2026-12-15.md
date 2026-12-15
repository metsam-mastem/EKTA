# EKTA Operational Continuity and Release Status

**Revision baseline:** 28b8f27b4d6fa3d0e7610fc2a9f30f136b4a7a46
**Updated:** 2026-12-15
**Canonical repository:** https://github.com/metsam-mastem/EKTA
**Default branch:** main

## Operating rule
This file is the repository-resident handoff. It is the durable source for resuming EKTA work without relying on a chat transcript or model memory. Always refresh the main SHA, open PR inventory, workflow evidence and issue state before continuing.

## Current repository state
- Default branch SHA observed: 28b8f27b4d6fa3d0e7610fc2a9f30f136b4a7a46.
- Recursive Git tree: 1,386 entries; this is a path count, not a repository byte-size measurement.
- License policy declared: Apache-2.0 for EKTA-authored code; CC-BY-SA-4.0 for EKTA-authored non-code. Third-party and uncertain historical content remain separately governed.
- SOURCE registry foundation PR #199 is merged; do not infer operational completeness from merge alone.
- Repository audit PR #200 is merged; the audit is refreshed in this workstream.
- Archive intake PR #7 is closed without merge. Recovery issue #214 owns the missing 14 original concept files; do not fabricate or promote them.

## Active pull requests at inspection

| PR | Topic | Head revision | CI at inspection | Disposition |
|---|---|---|---|---|
| #215 | Audit and continuity refresh | b9fe97bf446e28a21301feae8691e337228dae7a | Success on pre-rebase head | Rebase onto current main; exact-head CI after refresh |
| #216 | CAEA Art Science and Art Engineering expansion | d3852ab1350169fb4db4e915989d2a8110003766 | Success on pre-rebase head | Rebase and review navigation conflicts; exact-head CI required |

The above head SHAs are historical snapshots from the initial inspection. Always query GitHub for the current head before acting.
 
## Recovery queue
1. Archive recovery (#214): obtain all original source files, verify manifest SHA-256 values, then validate schema, IDs, provenance and rights. Until then, staging-only.
2. Atlas integration batch (#201–#204, #212): rebase or transplant each change onto current main; preserve all current files; merge overlapping README, UKA navigation and integration-map edits; run exact-head CI; inspect generated artifacts; merge only validated content.
3. Security: map every runtime endpoint to authentication/authorization requirements; keep local-only and network/SaaS deployment profiles distinct; prove negative and tenant-isolation tests before network exposure.
4. Repository coverage: generate revision-bound inventories for search, graph, docs, projects, runtime, integrations, tests and scripts; explicitly label exclusions.
5. Recovery testing: run isolated backup/restore drills and measure RPO/RTO.
6. Publication lifecycle: implement and test Draft → Validate → Review → Approve → Publish → Version → Supersede with immutable audit evidence.
7. Branch governance: inspect effective branch protection and rulesets; the observed main branch metadata reported protected=false. Enable PR/CI protections only through supported repository administration permissions.

## Merge acceptance contract
A PR may be merged only when its base is current main or a reviewed conflict-free merge is established; changed files and semantic impact are reviewed; no existing knowledge, identifiers, sources, submodules or user assets are deleted or silently rewritten; schema, link, provenance and domain validators pass; GitHub Actions succeeds on the exact PR head SHA; generated artifacts are reproducible; license and safety constraints are respected; and merge result plus post-merge main SHA are recorded.

## Evidence vocabulary
- PASS: test actually executed on the named SHA and passed.
- FAIL: test executed and failed.
- NOT RUN: test was not executed.
- BLOCKED: prerequisite or evidence is missing.
- HISTORICAL_VERIFIED: evidence applies to an older, explicitly named revision only.
- CURRENT_VERIFIED: evidence applies to the current named revision.

Never promote a historical CI result to current verification.

## Resume procedure
1. Read this file and docs/audits/EKTA_REPOSITORY_INTEGRITY_AUDIT_2026-12-15.md.
2. Read AGENTS.md, GOVERNANCE.md, CONTRIBUTING.md and the relevant subsystem README.
3. Query current main SHA and all open PRs/issues.
4. Reconcile this status file with GitHub before changing anything.
5. Continue from the highest-priority unblocked item and record every commit, test run, PR and merge SHA.


---

## Operational refresh — 2026-12-15T16:07Z

This section supersedes the earlier snapshot sections below wherever they conflict. The historical entries are retained for audit traceability.

### Current revision and repository metrics
- Current `main` SHA observed: `ebdcf1424458a50d3bce8a765ba82b9230e521fa`.
- GitHub repository metadata reports `size=4235` KB. This is GitHub's repository-size field, not a measured local clone size or a count of all external/LFS payloads.
- Current open-PR query returned an empty array: **0 open PRs** at inspection time.
- `main` branch metadata reports `protected=false`; protection is disabled and required status checks are empty. No effective ruleset was independently verified.
- Workflow run `49585028035` (`EKTA validation`, run 4127) is attached to exact `main` SHA `ebdcf1424458a50d3bce8a765ba82b9230e521fa`; status was `in_progress` at inspection. Result: **NOT YET DETERMINED**. Re-query this run before treating the revision as validated.

### Merged work confirmed in GitHub
- #201 Neurocognitive & Brain–Body Systems Atlas — merged.
- #202 Human Performance, Physical Education, Sport & Nutrition Atlas — merged.
- #203 Life Systems and Human Flourishing Atlas — merged.
- #204 Nature scientific-intelligence research workflow — merged.
- #212 Systems, Graphs, Vectors, Signals & Wave Phenomena Atlas — merged.
- #215 audit and continuity refresh — merged; its PR body explicitly records exact-head CI for final PR head `915a6df664c403e74d540b4820204bcd86efdc3d` as **NOT_RUN**. A prior CI success on `b9fe97bf446e28a21301feae8691e337228dae7a` is historical only.
- #216 CAEA Art Science and Art Engineering expansion — merged; its PR body records exact-head CI for `d36b4e42a034b8c54aa1f50e7e58e51e80a3b72d` as pending at merge time. Do not infer a pass from merge state.
- #218–#227 contain additional merged work including PROMETHEUS architecture/progress, Life Systems expansion, textbook rights-aware intake, Digital Competency Graph, canonical human-performance concepts, Nature Methods source records, CAEA workbench MVP and page-reviewed hardware research. Each PR's own merge SHA and CI evidence must be checked before making implementation or validation claims.
- #228 is closed without a merge; #230 is a separate merged TSPA visual-assets/catalog/CI change. Confirm supersession and asset parity before treating #228 as fully resolved.

### Open recovery and governance items
1. #214 — missing archive originals: **BLOCKED** until the original 15 concept files are supplied and their SHA-256 values, schema, IDs, provenance and rights are verified.
2. #217 — atlas integration tracking: reconcile its status with the confirmed merges #201–#204 and #212; close or update the issue after checking that no integration obligations remain.
3. Branch governance: enable and verify PR-only changes, required exact-head CI, stale-review dismissal and force-push/deletion restrictions. Current metadata proves protection is disabled; repository admin configuration is required.
4. Exact-head validation: inspect run 49585028035 and any later workflow runs for the current `main` SHA. Record every job conclusion.
5. Security, repository-wide coverage, backup/restore drills, publication lifecycle and third-party provenance remain open audit work; merge status alone does not close these controls.

### Evidence rule
A merged PR is a Git state transition, not a test result. For every claim, bind the evidence to the exact commit SHA, workflow run, test/job, and observed conclusion. Preserve `NOT RUN`, `BLOCKED`, and `HISTORICAL_VERIFIED` where applicable.

### Resume sequence
1. Refresh `main` SHA, open PRs, open issues and latest workflow runs.
2. Read this refresh section before relying on the historical snapshot below.
3. Inspect #214, #217 and current branch protection/rulesets.
4. Complete exact-SHA validation and update this file through a PR; do not commit directly to `main`.
