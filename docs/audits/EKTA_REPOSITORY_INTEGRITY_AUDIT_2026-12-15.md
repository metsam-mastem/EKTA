

---

## Post-audit evidence correction — 2026-12-15T16:07Z

This addendum supersedes conflicting historical PR-state and baseline statements above. The original audit snapshot is retained; it must not be interpreted as the current repository state.

### Current default branch
- Current `main` SHA observed: `ebdcf1424458a50d3bce8a765ba82b9230e521fa`.
- GitHub repository metadata reports `size=4235` KB; this is not a local clone measurement.
- Open pull requests: **0** at the time of the current open-PR query.
- Main branch protection: **disabled** (`protected=false`, protection enabled=false, required status checks empty).

### Corrections to prior statements
- PR #199 is **merged**, not an open draft. Its merge did not establish end-to-end SOURCE acquisition, quarantine, offline operation or artifact execution safety.
- PR #201, #202, #203, #204 and #212 are **merged**. Their merge states do not retroactively convert tests marked NOT RUN into passing tests.
- PR #215 is **merged** at merge commit `b49f1f0ed1cf5bb35ca52400dca4d510c942f06f`. Its final PR head was `915a6df664c403e74d540b4820204bcd86efdc3d`; the PR body records exact-head CI as **NOT_RUN**. The earlier success on `b9fe97bf446e28a21301feae8691e337228dae7a` is historical only.
- PR #216 is **merged** at `9fb9e7781a5656db5091aa06352d8bd717507979`. Its PR body records exact-head CI on `d36b4e42a034b8c54aa1f50e7e58e51e80a3b72d` as pending at merge time; no pass is asserted here.
- PR #218–#227 include further merged work. Their individual validation state must be read from each PR and exact-SHA workflow evidence, not inferred from the merge.
- PR #228 is closed without merge; PR #230 is a separate merged TSPA implementation. Asset/source parity between those changes remains a review item.

### Current main CI evidence
Workflow run `49585028035` (EKTA validation, run 4127) targets exact SHA `ebdcf1424458a50d3bce8a765ba82b9230e521fa`. It was **in_progress** when inspected at 2026-12-15T16:07:39Z. Final conclusion: **NOT YET DETERMINED**. Re-query the run and its jobs; do not label this SHA PASS until GitHub reports completed/success.

### Findings still open
- EKTA-AUD-001: third-party and historical file-level provenance/redistribution rights remain incomplete.
- EKTA-AUD-002: route-level authorization and tenant isolation are not evidenced; no network/SaaS readiness claim.
- EKTA-AUD-003/004: search and graph coverage remain selective and require revision-bound coverage metrics.
- EKTA-AUD-006: isolated backup/restore drill and measured RPO/RTO remain unproven.
- EKTA-AUD-007: governed publication lifecycle requires end-to-end acceptance evidence.
- EKTA-AUD-010: branch protection is disabled in current branch metadata; configure and verify effective rulesets.
- #214 remains BLOCKED until original archive files are supplied and verified.
- #217 must be reconciled with the already-merged atlas PRs; update or close only after checking residual obligations.

### Interpretation constraint
This is a repository-state correction, not a re-performance of the original full audit. No penetration test, legal opinion, full repository-wide provenance audit, independent restore drill or specialist empirical validation is claimed by this addendum.
