# EKTA Complete Git-Tree Evolution Census — 2026-12-09

**Repository:** https://github.com/metsam-mastem/EKTA  
**Baseline:** `c5868113dd3044837d840b29a588fd1a59b70e90`  
**Full-tree snapshot:** `63110efc94d7a41f691ae2cbafa9e1975ad783cc`  
**Current main after append-only follow-up:** `0ab389ea4db26ad7a51a41098188b53a0ebae0a1`  
**Method:** Recursive Git Trees API at both exact commits; compare tracked blob paths and blob SHAs.  
**Integrity:** both tree responses returned `truncated=false`.

## 1. Complete path-level census

| Measure | Baseline | Current | Delta |
|---|---:|---:|---:|
| Tracked file blobs | 90 | 421 | +331 |
| Added paths | — | — | 331 |
| Deleted paths | — | — | 0 |
| Modified paths | — | — | 17 |
| Unchanged paths | — | — | 73 |
| Changed paths | — | — | 348 |

At the tracked-file-path level, the repository has 331 additions, zero deletions and 17 modifications. The file count grew from 90 to 421 (+367.8%; current count is 4.68× baseline). The recursive tree census at `63110efc` returned `truncated=false`; subsequent commits added the census document and modified three existing documentation paths without adding or deleting further paths.

## 2. Distribution by top-level path

| Top-level path | Added | Deleted | Modified |
|---|---:|---:|---:|
| `.github` | 1 | 0 | 1 |
| `.gitmodules` | 1 | 0 | 0 |
| `AGENTS.md` | 1 | 0 | 0 |
| `architecture/` | 5 | 0 | 0 |
| `docs/` | 88 | 0 | 6 |
| `encyclopedia/` | 84 | 0 | 0 |
| `examples/` | 3 | 0 | 0 |
| `execution-lab/` | 1 | 0 | 0 |
| `integrations/` | 1 | 0 | 0 |
| `maps/` | 1 | 0 | 0 |
| `orchestration/` | 1 | 0 | 0 |
| `projects/` | 70 | 0 | 0 |
| `references/` | 4 | 0 | 0 |
| `research/` | 3 | 0 | 1 |
| `runtime/` | 11 | 0 | 3 |
| `rust/` | 3 | 0 | 0 |
| `schemas/` | 13 | 0 | 0 |
| `taxonomy/` | 2 | 0 | 0 |
| `templates/` | 7 | 0 | 0 |
| `tests/` | 16 | 0 | 2 |
| `tools/` | 10 | 0 | 1 |
| `upds/` | 1 | 0 | 0 |
| `workflows/` | 3 | 0 | 0 |
| `CHANGELOG.md` | 0 | 0 | 1 |
| `README.md` | 0 | 0 | 1 |
| `pyproject.toml` | 0 | 0 | 1 |
| **Total** | **330** | **0** | **17** |

## 3. Interpretation and limits

- Modified means same path exists in both trees but its blob SHA changed.
- No deleted paths were observed, so this path comparison found no path-level rename candidates.
- Zero path deletions does not prove semantic preservation inside the 17 modified files.
- This census does not calculate line additions/deletions. The Compare API's 300-entry cap makes its +17,270/-11 sums partial.
- This census does not establish correctness, provenance, licensing, security, runtime behavior or production readiness.
- Commit comparison for the full-tree snapshot `63110efc`: 56 ahead / 0 behind. Current main `0ab389ea`: 58 ahead / 0 behind.

## 4. Follow-up

1. Review the 17 modified paths semantically.
2. Run stable-ID collision and reference-resolution scans.
3. Validate source/evidence coverage across added records.
4. Map changed paths to exact PRs and commits.
5. Run clean-clone recovery and independent backup/restore drills.

**Status:** PASS for path/blob-SHA census; NOT RUN for semantic content audit, line census, global ID/reference integrity, recovery and release assurance.


## Current-main refresh — 2026-12-09

A later complete recursive Git Trees comparison against the same baseline was run after PR #58 and subsequent mainline commits. Both responses returned `truncated=false`.

- Baseline `c5868113dd3044837d840b29a588fd1a59b70e90`: 90 blobs.
- Current main `f4cfa878e86869702fc9296127a2557dfa2df6e8`: 421 blobs.
- Added: 331; removed: 0; modified: 17; unchanged: 73; changed paths: 348; net growth: +331.
- Commit comparison: 60 ahead / 0 behind.
- The 17 modified paths are semantically reviewed in `EKTA_SEMANTIC_AND_REFERENCE_AUDIT_2026-12-09.md`.

This section supersedes earlier current-main SHAs/counts in the historical snapshot above; those earlier observations remain preserved as dated history.


## Post-PR #60 mainline census — 2026-12-09

Exact recursive tree comparison at merge commit `a2b87d35abe77d29b7b2ed9c4d1d094cc045f078`:

- Baseline: 90 blobs; current main: 422 blobs.
- Added: 332; removed: 0; modified: 17; unchanged: 73; changed paths: 349; net growth: +332.
- Commit comparison: 72 ahead / 0 behind.
- Both recursive tree responses: `truncated=false`.

This supersedes the f4cfa snapshot counts in the prior refresh section. The 17 modified path set is unchanged.


## Post-PR #62 current-main census — 2026-12-09

At exact main SHA `bb75720e8d69a39c835eba6e2130926df4b2443d`:

- Baseline blobs: 90; current blobs: 425.
- Added: 335; removed: 0; modified: 17; unchanged: 73; changed paths: 352; net growth: +335.
- Commit comparison: 102 ahead / 0 behind.
- Both recursive Git Trees responses returned `truncated=false`.
- The tree path count increased through additive docs, audit tooling and tests only; no existing path was deleted.
