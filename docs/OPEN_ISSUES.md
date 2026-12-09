# Open Issues and Questions

1. **Owner decision:** EKTA-ADR-0003 remains PROPOSED; approve, revise or reject the UPDS cross-cutting/separable subsystem boundary.
2. **Latest CI:** verify the latest PR #23 head after the read-only registry API and test assertion updates.
3. **Recovery drill:** clean-clone recovery without ChatGPT/chat has NOT RUN.
4. **Backup drill:** independent portable archive and restore with checksum has NOT RUN.
5. **Registry write lifecycle:** current registry is read-only list/get; create/update, revisions, audit events and approval/promotion flows are NOT IMPLEMENTED.
6. **Traceability:** full typed chain source/need → requirement → decision → component → test/run → evidence → release is NOT IMPLEMENTED.
7. **Dashboard/starter:** completeness dashboard and project starter generator are NOT IMPLEMENTED.
8. **Artifact policy:** define binary evidence storage, checksum, access, retention and external artifact references.
9. **Schema status model:** decide whether lifecycle, implementation, verification, approval and evidence maturity remain independent dimensions before expanding schema.
10. **Taxonomy mapping:** map document families to existing territories/domains/layers/types without changing canonical registry counts.
11. **License:** EKTA license remains undecided; do not add license file or infer reuse rights.
12. **External standards:** verify edition/status/rights before asserting conformance.
13. **Archive fidelity:** session archive is a structured context summary, not a verbatim raw ChatGPT transcript.
14. **PR status:** PR #23 remains draft and unmerged pending review; old PR #3 is closed, not merged.


15. **Latest manifest CI:** corrected manifest at commit `7577f43f20de2ec166257a79cc2a238fea79c470` parses as YAML, but no full CI pass has been observed on that exact head after the prior manifest-format failure.


---

## Corrected live issue reconciliation — 2026-12-09 (after PR #51)

PR #51 established that GitHub Compare API returns at most 300 changed-file entries. Therefore the 300 observed paths and +17,270/-11 sums are partial observations, not exhaustive totals. The 54 commits ahead / 0 behind is the reliable commit comparison. A complete changed-file inventory requires clone/tree-based comparison.

Current operational references:
- PR #23 and #8: CLOSED / unmerged; not active.
- PR #9: CLOSED / unmerged as a PR; collaboration assets are present on main.
- PR #50 and #51: MERGED.
- PR #52: CLOSED / unmerged because its state report used the capped counts as totals; corrected snapshot is being prepared from current main.
- PR #7: OPEN / Draft / BLOCKED by incomplete archive transfer, canonical ID collision and provenance/license review.
- PR #25: OPEN / Draft / BLOCKED by branch divergence and upstream ownership/license/supply-chain review.

Never merge #7 or #25 as-is. Preserve their original branches, source archives, submodule pin and evidence.


### Complete tree inventory correction — 2026-12-09

The full recursive Git tree comparison is now complete for baseline `c5868113dd3044837d840b29a588fd1a59b70e90` to main `12ef205ec82b8534a96641461307a842a7313421` (both tree responses untruncated): 330 added blob paths, 0 deleted paths, 17 modified paths, 73 unchanged paths; 347 changed paths total. This supersedes the earlier minimum-only count of 300 returned by the capped Compare API. Line totals remain partial; semantic content review remains NOT RUN. See [tree diff census](audits/EKTA_REPOSITORY_TREE_DIFF_2026-12-09.md).
