# EKTA Complete Git-Tree Evolution Census — 2026-12-09

**Repository:** https://github.com/metsam-mastem/EKTA  
**Baseline:** `c5868113dd3044837d840b29a588fd1a59b70e90`  
**Current main snapshot:** `12ef205ec82b8534a96641461307a842a7313421`  
**Method:** Git Trees API recursive tree for each exact commit; compare tracked blob paths and blob SHAs.  
**Tree response integrity:** both responses reported `truncated=false`.

## 1. Complete path-level result

| Measure | Baseline | Current | Delta |
|---|---:|---:|---:|
| Tracked file blobs | 90 | 420 | +330 |
| Added paths | — | 330 | +330 |
| Deleted paths | — | 0 | 0 |
| Modified paths (same path, changed blob SHA) | — | 17 | 17 |
| Unchanged paths (same path and blob SHA) | — | 73 | 73 |
| Changed file paths | — | 347 | 347 |

**Conclusion:** At the tracked-file-path level, this comparison found 330 additions, zero deletions and 17 modifications. The repository has grown from 90 to 420 tracked file blobs (+366.7% relative to the baseline file count; current file count is 4.67× baseline).

This is stronger than the GitHub Compare API's 300-entry response, which was capped and could not establish the full path count.

## 2. Change distribution by top-level path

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

- A path is classified as modified when the same path exists in both trees but has a different blob SHA.
- Added/deleted counts are path-level; because no deleted paths were observed, there are no path-level rename candidates in this comparison.
- A zero-deletion result does not prove that no content was semantically removed inside modified files. Review the 17 modified files and relevant history for semantic changes.
- This census does not calculate line additions/deletions. The Compare API response returned at most 300 changed files; its +17,270/-11 line totals are partial and must not be presented as complete.
- The census does not validate correctness, source provenance, legal rights, runtime behavior, security, or production readiness.
- The commit comparison reported 54 commits ahead / 0 behind for the same baseline/current mainline comparison.

## 4. Required follow-up

1. Review the 17 modified paths semantically and record any removed or superseded content.
2. Run deterministic stable-ID collision and reference-resolution scans.
3. Validate source and evidence coverage across newly added records.
4. Map changed files to merged PRs/commits for full change provenance.
5. Run clean-clone recovery and independent backup/restore drills.

**Status:** COMPLETE for path/blob-SHA census; NOT RUN for semantic content audit, line census, global ID/reference integrity, recovery and release assurance.
