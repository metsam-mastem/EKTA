# EKTA Repository Evolution Audit — 2026-12-09 (Post Studio Integration)

**Audit type:** additive repository evolution and active-PR reconciliation  
**Canonical repository:** https://github.com/metsam-mastem/EKTA  
**Default branch:** `main`  
**Main revision at audit close:** `ea9ff47535864e90a7425dbe34a5c5802cd74843`  
**Comparison baseline:** `c5868113dd3044837d840b29a588fd1a59b70e90` (2026-11-24 state used in the prior GitHub Docs integration work)  
**Method:** GitHub Compare API, PR metadata/patch inspection, exact-head Actions workflow run inspection.

## 1. Executive measurement

Between the comparison baseline and the current mainline immediately after PR #49:

| Metric | Observed |
|---|---:|
| Commits ahead | 52 |
| Commits behind | 0 |
| Changed paths | 300 |
| Added lines | 16,995 |
| Deleted lines | 11 |
| Net line growth | 16,984 |
| Open PRs observed before PR #49 merge | 3 (#49, #25, #7) |
| PR #49 changes | 7 files, +612 / -0 |

The 11 deletions are not evidence of wholesale loss; however, line-count metrics alone do not prove semantic preservation. Review each rename, path and identifier through Git history and the relevant validator.

## 2. Change distribution by repository root

| Root | Changed paths | Additions | Deletions |
|---|---:|---:|---:|
| `.github` | 2 | 45 | 1 |
| `.gitmodules` | 1 | 3 | 0 |
| `AGENTS.md` | 1 | 51 | 0 |
| `CHANGELOG.md` | 1 | 19 | 0 |
| `README.md` | 1 | 45 | 2 |
| `architecture/` | 5 | 401 | 0 |
| `docs/` | 86 | 6,740 | 8 |
| `encyclopedia/` | 84 | 5,875 | 0 |
| `examples/` | 3 | 117 | 0 |
| `execution-lab/` | 1 | 44 | 0 |
| `integrations/` | 2 | 13 | 0 |
| `maps/` | 1 | 39 | 0 |
| `orchestration/` | 1 | 259 | 0 |
| `projects/` | 70 | 3,252 | 0 |
| `pyproject.toml` | 1 | 1 | 0 |
| `references/` | 4 | 91 | 0 |
| `research/` | 4 | 0 | 0 |
| `runtime/` | 14 | 0 | 0 |
| `rust/` | 3 | 0 | 0 |
| `schemas/` | 13 | 0 | 0 |
| `taxonomy/` | 2 | 0 | 0 |
| **Total** | **300** | **16,995** | **11** |

Counts are the Compare API's path-level totals for the baseline-to-main comparison. A changed path is not necessarily a new file; a file may have additions and deletions. The comparison response was not marked too large.

## 3. Major evolution themes observed

1. **Repository governance and architecture:** `AGENTS.md`, unified architecture, machine-readable integration map, coverage boundaries, canonical artifact policy, continuity and orchestration documents.
2. **Traceability and evidence:** claim, event and typed traceability schemas, validators and tests. The new `EKTA-EVT-` namespace avoids reusing the historical `EKTA-EVD-` prefix observed in the evidence index.
3. **Engineering knowledge expansion:** semiconductor/processor/MCU atlas and canonical concept records; EID electronics identification; computational engineering and spatial sciences (CESA); mathematical and coordinate foundations.
4. **Executable workbenches:** EID runtime, CESA browser workbench, Android Forge local CLI foundation, and existing Python runtime/workspace improvements.
5. **Language and model foundations:** VEL, USDO and engineering organization crosswalks, with subsystem-specific contracts and validators.
6. **Independent project connections:** GTC is connected as a pinned submodule; 3DCAP remains a separate integration proposal and must retain independent source ownership.
7. **Product direction:** EKTA Studio has now been merged as an additive architecture foundation.

These themes are based on changed paths, PR descriptions, inspected documents and workflow records. They do not imply that every proposed feature is implemented.

## 4. PR #49 — EKTA Studio

- Result: MERGED.
- Merge commit: `ea9ff47535864e90a7425dbe34a5c5802cd74843`.
- Head tested: `6312e2356daef98921f5fa4d3c8581402c88d802`.
- Change: 7 files, +612 / -0.
- Exact-head Actions run: [48370007818](https://github.com/metsam-mastem/EKTA/actions/runs/48370007818) — SUCCESS.
- Completed job: `docs-and-runtime`; documentation, schema/subsystem validators, unit/runtime, VES, frontend and graph export steps all completed successfully.
- Scope: architecture documentation and roadmap only. A complete IDE, CAD engine, 3D engine integration, semantic index, Android build farm or autonomous agent runtime is not thereby implemented.

## 5. Remaining open pull requests

### PR #25 — 3DCAP integration
- OPEN / Draft / currently non-mergeable.
- Branch: `integration/3dcap-capture-reconstruction-v0.1`.
- Branch comparison against current main: 13 commits ahead / 52 behind; diverged.
- Patch: 15 paths, +585 / -0 on its branch comparison.
- Contains a submodule pointer and integration dossiers; it does not copy the upstream application source into EKTA.
- The PR documents that 3DCAP has no declared license at the inspected revision and EKTA's repository-wide license is undecided.
- Remediation: port the reviewed documentation to a fresh mainline branch; preserve exact submodule commit and separate ownership; validate Gitlink mode, .gitmodules, CI checkout behavior and links. Keep code/data extraction and redistribution blocked until rights are documented. Do not merge the stale branch.

### PR #7 — concept archive intake
- OPEN / Draft / currently non-mergeable.
- Branch: `archive-intake/ekta-concepts-2026-11-23`.
- Branch comparison against current main: 3 commits ahead / 53 behind; diverged.
- Patch: 3 staged paths, +114 / -0.
- Only the proposed `EKTA-CON-000008` Operating System record is staged; the other 14 source records are not transferred.
- The proposed ID collides with an existing canonical record in main. The intake's manifest and original hashes must be preserved.
- Remediation: locate the original archive, transfer all 15 source files byte-for-byte, verify hashes, assign separate intake IDs (not canonical IDs), validate schemas/taxonomy/relationships and provenance, and only then propose canonical promotion through a separate reviewed PR. Do not merge the current branch as-is.

### Historical PR #8 — GitHub Docs source integration
- CLOSED / NOT MERGED.
- Its source record, crosswalk and workflow were not carried into main by that PR.
- Do not reopen or merge the stale branch blindly. Reconcile its useful content against the current source registry and architecture if GitHub Docs remains an active source.

## 6. Preservation and architecture risks to address

- Existing workstream registers and dated snapshots contain older states. Append fresh snapshots; do not rewrite historical records.
- There are overlapping architecture, integration, continuity and workstream documents. Establish one authoritative current index and preserve historical records with explicit supersession links.
- Stable IDs require a deterministic full-tree collision scan, not only indexed-text search.
- The proposed Studio four-identity asset envelope is illustrative. Do not promote it to a normative schema until an ADR, compatibility analysis, migration strategy and tests exist.
- Candidate tool lists are not approved dependencies. License, platform, security, cost and packaging review must precede installation or bundling.
- GTC and 3DCAP remain independent projects; a submodule pointer is not a license grant.
- Search/graph coverage remains bounded by the current runtime implementation; do not describe the repository as fully indexed or semantically searchable.
- Main's 11 deletions in the comparison window require path-level historical review if a semantic preservation guarantee is needed.

## 7. Immediate execution order

1. Keep PR #49 merged and preserve its exact CI evidence.
2. Create a fresh 3DCAP integration branch from current main; port only additive documentation and a correctly typed Git submodule link; validate and run CI.
3. Recover the original concept archive and rebuild PR #7 as a complete staging-only intake with no canonical ID collision.
4. Reconcile the GitHub Docs source integration as a new additive source-registry change only if its source files and workflow remain relevant; do not reuse PR #8's closed branch.
5. Add deterministic repository-wide ID/path/link/manifest checks and publish a new state snapshot.
6. Build EKTA Studio Phase 1 as a read-only asset catalog before introducing write APIs or new identity schemas.

## 8. Evidence state

- Baseline-to-main comparison: PASS (52 commits; 300 paths; +16,995 / -11).
- PR #49 exact-head Actions run: PASS.
- PR #25 merge readiness: FAIL/BLOCKED (diverged branch and unresolved mergeability; licensing boundary still applies).
- PR #7 merge readiness: FAIL/BLOCKED (diverged branch, incomplete intake, canonical ID collision).
- PR #8: CLOSED / NOT MERGED.
- Full semantic audit of all 300 paths: NOT RUN.
- Clean-clone recovery and restore drill: NOT RUN.
- Repository-wide stable-ID collision scan: NOT RUN.


## 9. Measurement correction — GitHub Compare API file-list ceiling

A subsequent check identified an important API constraint: GitHub's Compare API limits the returned changed-file list to 300 entries. The earlier response contained exactly 300 file entries, so it may have been truncated at the endpoint's maximum. Consequently:

- The 54-commit ahead / 0-behind comparison is the reliable commit-count result for the current mainline.
- The 300 returned file entries are a **minimum observed count**, not a proven total changed-file count.
- The reported +17,270 / -11 are sums over the returned file entries only and must be treated as partial lower-bound statistics, not complete repository-wide line totals.
- The root-level distribution table in section 2 is a distribution of the returned 300 entries only, not a complete census.
- The earlier 52-commit snapshot's 300 entries and +16,995 / -11 have the same limitation.

Do not use the 99.94% addition ratio as a whole-repository preservation guarantee. A complete inventory requires a paginated Git Trees comparison or an independent clone-based path/diff inventory. The audit's qualitative themes and exact PR #49/#50 evidence remain valid.


## 10. Correction — GitHub Docs integration artifacts are present on main

The initial PR #8 was closed without merge, but a fresh inspection of the current mainline confirms that the following artifacts are present:
- `research/sources/EKTA-SRC-000009-github-docs.md`
- `research/RESEARCH_REGISTER.md` entry `EKTA-SRC-000009`
- `references/sources/github-docs-taxonomy-map.yml`
- `references/sources/README.md`
- `docs/GITHUB_DOCS_INTEGRATION.md`
- `workflows/INGEST_GITHUB_DOCS.md`
- User documentation and Master Handoff links to the source.

Therefore, the earlier statement that these files were not carried into main was incorrect. The source integration metadata is present in main, but PR #8 itself remains CLOSED / NOT MERGED. The exact later commit(s) that introduced these files have not yet been traced. Full GitHub Docs article download and canonical concept extraction remain NOT RUN.


## 11. Correction — Collaboration Atlas PR #9 artifacts are present on main

PR #9 is CLOSED / NOT MERGED, but all 12 paths listed in its PR file manifest were independently fetched from the current mainline and confirmed present. This includes the collaboration method record `EKTA-MTH-000001`, standards/source reference, five collaboration templates, and navigation/handoff updates. Therefore, PR #9's work is already represented in main through subsequent repository history; the PR itself must not be merged or reopened. The exact carrying commit has not been isolated.


## 12. Complete tree census reconciliation

The complete recursive Git Trees census is now available in [EKTA_REPOSITORY_TREE_DIFF_2026-12-09.md](EKTA_REPOSITORY_TREE_DIFF_2026-12-09.md). It supersedes the earlier Compare API-only path estimate. At the full-tree snapshot `63110efc`, 90 baseline blobs were compared with 420 current blobs: 330 additions, zero deletions, 17 modified paths, 73 unchanged and 347 changed paths. The census document itself was then added as one new tracked path; PR #56 later modified three existing documentation files without adding/deleting paths. Therefore current main `0ab389ea` has 421 tracked file blobs, 331 added paths, zero deleted paths, 17 modified paths, 73 unchanged paths and 348 changed paths. The current main is 58 commits ahead / 0 behind the baseline.

This path census is exact for tracked paths across the stated revisions. It does not provide line-level change totals or semantic preservation proof for the 17 modified paths.
