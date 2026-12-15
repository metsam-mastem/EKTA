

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
