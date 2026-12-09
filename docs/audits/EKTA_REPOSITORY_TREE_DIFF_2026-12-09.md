# EKTA Complete Git-Tree Evolution Census — 2026-12-09

**Repository:** https://github.com/metsam-mastem/EKTA  
**Baseline:** `c5868113dd3044837d840b29a588fd1a59b70e90`  
**Current main:** `63110efc94d7a41f691ae2cbafa9e1975ad783cc`  
**Method:** Recursive Git Trees API at both exact commits; compare tracked blob paths and blob SHAs.  
**Integrity:** both tree responses returned `truncated=false`.

## 1. Complete path-level census

| Measure | Baseline | Current | Delta |
|---|---:|---:|---:|
| Tracked file blobs | 90 | 420 | +330 |
| Added paths | — | — | 330 |
| Deleted paths | — | — | 0 |
| Modified paths | — | — | 17 |
| Unchanged paths | — | — | 73 |
| Changed paths | — | — | 347 |

At the tracked-file-path level, the repository has 330 additions, zero deletions and 17 modifications. The file count grew from 90 to 420 (+366.7%; current count is 4.67× baseline).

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
- Commit comparison for the same baseline/current mainline: 54 ahead / 0 behind.

## 4. Follow-up

1. Review the 17 modified paths semantically.
2. Run stable-ID collision and reference-resolution scans.
3. Validate source/evidence coverage across added records.
4. Map changed paths to exact PRs and commits.
5. Run clean-clone recovery and independent backup/restore drills.

**Status:** PASS for path/blob-SHA census; NOT RUN for semantic content audit, line census, global ID/reference integrity, recovery and release assurance.
