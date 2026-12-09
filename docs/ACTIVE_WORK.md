# Active Work Register

**Snapshot:** 2026-12-02  
**Canonical branch:** `main`  
**Latest observed main:** `0405d872561628db287bb4f69338a6e9e2a27fb0`  
**Latest observed main CI:** [run 46812817760](https://github.com/metsam-mastem/EKTA/actions/runs/46812817760) — SUCCESS

This register distinguishes implementation from verification. A merged change is not automatically a verified operational capability; each claim is bounded by its recorded evidence.

| ID | Work package | Status | Next action / acceptance gate |
|---|---|---|---|
| EKTA-WP-001 | EID read-only runtime and browser workbench v0.2.0 | MERGED; CI PASS | Expand only with schema-first, evidence-preserving changes; retain read-only canonical boundary until write lifecycle is designed. |
| EKTA-WP-002 | Semiconductor / processor / MCU atlas | MERGED; 35 canonical concept records indexed | Continue manufacturer-backed, variant-specific coverage; verify MPN, package, datasheet revision, lifecycle and provenance per record. |
| EKTA-WP-003 | EID pilot case EID-CASE-0001 (7N60C) | AMBIGUOUS | Acquire discriminating marking/package/manufacturer evidence; do not infer pinout or ratings from partial top-mark. |
| EKTA-WP-004 | Engineering foundations and cross-domain architecture | MERGED in main (PR #28) | Maintain source and relationship integrity; do not reopen superseded branches without a scoped defect. |
| EKTA-WP-005 | UPDS document registry and continuity package | IMPLEMENTED in merged integration history | Clean-clone human recovery and independent backup/restore drill remain NOT RUN. |
| EKTA-WP-006 | Typed traceability and controlled document write lifecycle | NOT IMPLEMENTED / PARTIAL FOUNDATION | Specify immutable revisions, optimistic concurrency, audit events, typed relations and acceptance tests before implementation. |
| EKTA-WP-007 | Archive concept-series intake (IDs 000008–000022) | BLOCKED in open Draft PR #7 | Resolve ID collision with existing canonical records; transfer all originals; verify source hashes, schema, taxonomy, provenance and license before promotion. |
| EKTA-WP-008 | 3DCAP source connection | BLOCKED in open Draft PR #25 | Complete upstream license/ownership and supply-chain review; keep submodule-only boundary until approved. |
| EKTA-WP-009 | Runtime security and deployment posture | PARTIAL / NOT PRODUCTION-READY | Define supported bind/auth model, threat model, backup/restore recovery and resource limits; test exposed deployment separately from localhost. |
| EKTA-WP-010 | Semantic/hybrid retrieval and graph-grounded answers | NOT IMPLEMENTED as a verified capability | Establish retrieval benchmark, provenance propagation and abstention tests before enabling AI-backed answers. |
| EKTA-WP-011 | Release and distribution | NOT PRODUCTIZED | Define versioned release checklist, reproducible package, license decision, SBOM and user-facing install/recovery path. |

## Current pull-request disposition

- **PR #7 — archive concept-series intake:** OPEN / Draft. Not merge-ready: only the initial record is staged; 14 records remain untransferred and the proposed ID range has a collision requiring explicit resolution.
- **PR #25 — 3DCAP integration:** OPEN / Draft. Not merge-ready: upstream licensing/ownership and supply-chain approval remain gates. The submodule pointer is not permission to copy, execute, vendor or redistribute upstream material.
- **PR #35 — EID runtime v0.2.0:** MERGED as `7b98e50ee6f57e59af9e7e310f7dee73c3802aa9`; main CI subsequently passed.
- **PR #28 — consolidated engineering foundations:** MERGED; superseded source PRs remain historical and must not be re-merged.

## Operational rules

1. `IMPLEMENTED` means code or documentation exists.
2. `PASS` requires a successful check tied to an exact commit SHA.
3. `VERIFIED` requires the relevant acceptance criteria and conditions to be recorded.
4. `NOT RUN`, `BLOCKED`, `AMBIGUOUS` and `PARTIAL` are first-class states; never silently promote them.
5. Preserve project identity, Git history, source provenance and license boundaries.
6. Do not delete, reassign or overwrite canonical IDs without a reviewed migration record.
7. Do not merge a Draft PR or bypass a failed/missing required check merely to clear the queue.

## Next execution order

1. Resolve archive ID collision and locate the original source archive; then complete PR #7 intake with hash-preserving tests.
2. Complete PR #25 legal/supply-chain gate or retain it blocked.
3. Execute clean-clone recovery and independent backup/restore drill.
4. Specify and test immutable document revision/write lifecycle and typed traceability.
5. Harden deployment boundaries and publish a reproducible release only after license and security gates.



---

## Latest verified update — 2026-12-09 (post-Studio merge)

This additive section updates the current interpretation without rewriting the 2026-12-02 historical snapshot above.

- Main SHA: `ea9ff47535864e90a7425dbe34a5c5802cd74843`.
- Since baseline `c5868113`: 52 commits ahead; 300 changed paths; +16,995 / -11.
- PR #49 EKTA Studio: MERGED; 7 files, +612/-0; exact-head Actions run 48370007818 SUCCESS.
- PR #25 3DCAP: OPEN/Draft/non-mergeable; 13 ahead/52 behind; clean-branch remediation and rights review required.
- PR #7 archive intake: OPEN/Draft/non-mergeable; 3 ahead/53 behind; 1/15 records staged; CON-000008 collision unresolved.
- PR #8 GitHub Docs: CLOSED/NOT MERGED; do not reuse its stale branch.
- Full semantic audit, repository-wide ID scan and clean-clone recovery: NOT RUN.

See [post-Studio repository evolution audit](audits/EKTA_REPOSITORY_AUDIT_2026-12-09_POST_STUDIO.md).


### Measurement limitation correction — 2026-12-09

The Compare API changed-file array has a 300-entry ceiling. The audit's 300 returned paths and +17,270/-11 totals are partial observations, not proven repository-wide totals. The 54 commits ahead / 0 behind is the reliable commit comparison. Full path/line inventory remains NOT RUN.


---

## Corrected live reconciliation — 2026-12-09 (after PR #51)

**Main SHA at snapshot:** `12ef205ec82b8534a96641461307a842a7313421`  
**Exact-head main CI:** run 48372156921 passed on parent SHA `a29338f5e6e703a8f6a74e17c5b2c18bedc8a7ea`; PR #51 then merged append-only audit corrections. Check the latest main-head run before treating this snapshot as CI evidence.

### Repository evolution — corrected interpretation

Compare baseline: `c5868113dd3044837d840b29a588fd1a59b70e90`.

- **54 commits ahead / 0 behind:** reliable GitHub compare commit count.
- **At least 300 changed paths:** GitHub Compare API returned exactly its 300-file maximum; total path count is not established.
- **+17,270 / -11 lines:** partial sums over the returned 300 paths only; not complete repository totals.
- **498 recursive tree entries:** observed full tree at snapshot SHA (current repository inventory, not changed-file count).
- A complete changed-path and line census remains NOT RUN; use a full Git clone/tree comparison.

Do not present the 300-path or line totals as exhaustive. Do not treat the low observed deletion count as proof that no content was lost.

### Architecture and delivery areas observed on main

UMSF and coordinate semantics; unified architecture/control-plane and JARYAN OS foundation; EID runtime/workbench; CESA geometry/units/frames and Rust crate; JARYAN Android Forge local CLI; EKTA Studio architecture and asset identity; claim/evidence/traceability contracts; canonical artifact governance and vendor atlases; collaboration atlas/templates.

These are scoped foundations and assets, not a blanket production-readiness claim.

### PR disposition at snapshot

- PR #50 post-Studio audit: MERGED.
- PR #51 Compare API measurement correction: MERGED.
- PR #49 EKTA Studio, #48/#47 Android Forge, #46 CESA, #45 artifact governance/vendor atlas, #44 traceability contracts: MERGED.
- PR #25 3DCAP: OPEN/Draft/BLOCKED; last measured branch was 13 ahead / 53 behind, 15 paths and +585/-0; rights/supply-chain gate remains.
- PR #7 concept archive: OPEN/Draft/BLOCKED; last measured branch was 3 ahead / 54 behind, 3 paths and +114/-0; 1/15 records staged and CON-000008 collision unresolved.
- PR #52 was closed unmerged because its snapshot overstated capped Compare API statistics; this corrected branch supersedes it.
- PR #9 collaboration atlas: closed unmerged as a PR; its files are present on main through later integration history.

Historical entries remain unchanged. Refresh GitHub state before any later merge decision.


### Complete Git-tree comparison correction — 2026-12-09

A complete recursive Git Trees API comparison (both trees reported `truncated=false`) is now available for baseline `c5868113dd3044837d840b29a588fd1a59b70e90` versus main `12ef205ec82b8534a96641461307a842a7313421`. This supersedes the earlier capped Compare API path-count interpretation:

- Baseline tree: 90 blobs; current tree: 420 blobs.
- **330 new file paths, 0 deleted file paths, 17 modified file paths, 73 unchanged file paths.**
- **347 changed file paths in total**; net tracked-file growth +330.
- The 300 Compare API entries were capped; the +17,270/-11 line sums remain partial and must not be used as complete line totals.
- This is a path/blob-SHA comparison, not a semantic review of every changed file. No path-level deletions were observed; content-level semantic preservation still requires review.

See [complete Git-tree diff census](audits/EKTA_REPOSITORY_TREE_DIFF_2026-12-09.md).
