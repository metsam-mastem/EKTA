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