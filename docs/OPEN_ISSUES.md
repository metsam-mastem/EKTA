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

## Current repository and PR reconciliation — 2026-12-09 (post tree census)

**Current main:** `c793323ac876d5a79d6cdc4a30011e5298d9761f`  
**Comparison baseline:** `c5868113dd3044837d840b29a588fd1a59b70e90`

### Verified tracked-path census

The complete recursive Git Trees census is documented in [EKTA_REPOSITORY_TREE_DIFF_2026-12-09.md](audits/EKTA_REPOSITORY_TREE_DIFF_2026-12-09.md). The exact full-tree snapshot returned `truncated=false` for both trees. Subsequent commits only added/modified audit documentation and did not add or delete further tracked paths.

- Baseline: 90 tracked file blobs.
- Current tracked file blobs: 421.
- Added paths: 331; deleted paths: 0; modified paths: 17; unchanged paths: 73.
- Changed paths: 348; net tracked-file growth: +331.
- Commit comparison: 59 ahead / 0 behind.
- Compare API line sums remain partial due the 300-file response ceiling; complete line census is NOT RUN.

### Active PR disposition

- **PR #7 — concept archive intake:** OPEN / Draft / BLOCKED. Current branch remains diverged (3 commits ahead / 59 behind at last comparison). Only 1 of 15 records is staged; the proposed `EKTA-CON-000008` collides with an existing canonical record. The original archive `organized_project_files.zip` was not found in the accessible conversation/Library file search. Do not merge or promote. Recover the original archive, preserve original bytes/hashes, and use separate intake identifiers before canonical promotion.
- **PR #25 — 3DCAP integration:** OPEN / Draft / BLOCKED. Current branch remains diverged (13 commits ahead / 58 behind at last comparison). It contains a submodule pointer and integration documentation; do not merge the stale branch. Port selectively to a clean mainline branch only after Gitlink/.gitmodules/CI verification. Preserve project separation and do not vendor/copy upstream source or assets without explicit rights review.

### Closed or superseded PRs

- #8 GitHub Docs and #9 Collaboration Atlas: CLOSED / NOT MERGED as PRs, but their source/knowledge artifacts are present on main; all 12 paths from #9 were verified.
- #49 EKTA Studio, #50 repository audit, #51 Compare API correction, #53 GitHub Docs status reconciliation, #56 Collaboration PR #9 reconciliation, and #58 complete tree census refresh: MERGED.
- #52, #54, #55 and #57: CLOSED / NOT MERGED as superseded/stale snapshots; branches preserved.

### Remaining integrity work

1. Semantic review of the 17 modified paths: NOT RUN.
2. Full line-level diff census: NOT RUN.
3. Repository-wide stable-ID and reference-resolution scan: NOT RUN.
4. Clean-clone recovery and backup/restore drill: NOT RUN.
5. Runtime threat model, authorization, release and repository license decisions: OPEN.

Do not merge PR #7 or #25 as-is. A merge-ready state requires a fresh-main branch, exact-head CI PASS, and explicit resolution of the blockers above.


---

## Integrity review update — 2026-12-09 (main SHA f4cfa878)

1. **Evidence namespace contract:** `schemas/claim.schema.json` previously accepted legacy `EKTA-EVD-` values for `evidence_ids`, while `schemas/evidence.schema.json` and `docs/TRACEABILITY_MODEL.md` define evidence events as `EKTA-EVT-`. Regression test first failed on PR #60's test-only commit; schema correction now aligns claim references with evidence-event IDs. Legacy `EKTA-EVD-` records remain untouched.
2. **Android Forge documentation drift:** root README, repository map and Android Forge plan overstated the absence of a CLI despite the merged `jaf` CLI foundation. PR #60 corrects maturity statements without claiming Gradle builds, APK/AAB generation, signing or device validation.
3. **Identifier/reference coverage:** current `validate_docs.py` checks duplicate IDs only in top-level concept records, taxonomy values and local Markdown links. `validate_traceability.py` checks JSON Schema validity, not cross-record endpoint resolution. EID, UPDS and orchestration validators cover their own domains. A deterministic scan of every tracked text blob, all ID namespaces, and all source/evidence/traceability endpoints remains NOT RUN.
4. **Known stable-ID collision:** PR #7's staged Operating System record uses `EKTA-CON-000008`, already assigned to Hardware Knowledge Atlas. PR #7 remains blocked and unmerged.
5. **Current source record:** `EKTA-SRC-000009` exists as a RESEARCHED GitHub Docs source record and is referenced by the research register, source index and intake workflow. Full source-page archive and concept extraction remain NOT RUN; registration is not blanket verification.
6. **Collaboration integration:** collaboration method `EKTA-MTH-000001`, source register and templates are present. The 14-area Engineering Organization view is a PROPOSED crosswalk validated against canonical territory IDs; EKTA Studio's asset identity model remains PROPOSED. No duplicate collaboration schema or runtime was introduced.
7. **Recovery and release:** clean-clone recovery, independent backup/restore, production threat model, repository license decision and release readiness remain OPEN / NOT RUN.

Exact current-main CI evidence: run `48373900293`, head `f4cfa878e86869702fc9296127a2557dfa2df6e8`, conclusion SUCCESS. PR #60 must pass on its final exact head before merge.


---

## Post-merge verification — 2026-12-09

- PR #60 merged as `a2b87d35abe77d29b7b2ed9c4d1d094cc045f078`.
- Exact PR-head CI run `48375018733`: SUCCESS; test/schema/documentation/runtime/frontend/graph gates passed.
- Exact merge-commit CI run `48375167934`: SUCCESS on main.
- Claim `evidence_ids` now aligns with `EKTA-EVT-` event IDs. Legacy `EKTA-EVD-` records are unchanged.
- Android Forge docs now distinguish the implemented local CLI foundation from unimplemented Gradle builds, APK/AAB, signing and device validation.
- Latest complete tree census: 422 tracked blobs; 332 added, 0 removed, 17 modified, 73 unchanged; 72 commits ahead / 0 behind vs `c5868113`.
- Remaining global identifier/reference scan, recovery/backup drills, runtime threat model and release/license decisions remain NOT RUN / OPEN.


---

## Identifier-integrity scan result — 2026-12-09

The earlier NOT RUN status is superseded by PR #62 candidate scan evidence:

- Exact scan head: `4615be62c2d90c54f82056f1d03acc30186d5b59`.
- CI run: `48377544646`, SUCCESS; scanner ran with `--strict-references`.
- 421 text files scanned, 370 canonical files analyzed, 51 fixtures excluded from canonical identity indexing.
- 72 unique declarations, 164 references, 0 duplicate declarations, 0 unresolved references, 0 JSON/YAML parse errors.
- Staging paths are scanned so proposed records cannot silently reuse canonical IDs. PR #7's `EKTA-CON-000008` collision remains a confirmed blocked-branch issue.

The global EKTA identifier/reference scan is now implemented and CI-gated on the candidate branch. Other namespace families remain governed by their domain validators (EID, UPDS, orchestration, organization); this scanner does not claim to validate arbitrary non-EKTA identifiers.


---

## Final mainline state — 2026-12-09

- PR #62 merged as `bb75720e8d69a39c835eba6e2130926df4b2443d`; exact merge-commit CI run `48378007692` completed SUCCESS.
- Deterministic EKTA identifier scan is now CI-enforced with strict reference resolution.
- Mainline scan: 72 unique declarations, 168 references, 0 duplicate declarations, 0 unresolved references and 0 JSON/YAML parse errors across 371 canonical text files (51 test/template/example fixtures excluded from canonical identity indexing).
- Current tree: 425 blobs; 335 added, 0 removed, 17 modified, 73 unchanged; 102 commits ahead / 0 behind vs baseline.
- PR #7 remains blocked by the known `EKTA-CON-000008` collision; its branch is 3 ahead / 102 behind. PR #25 remains blocked by licensing/ownership review; its branch is 13 ahead / 101 behind.
- The global EKTA identifier/reference scan is no longer an open task. Domain-specific validators remain responsible for EID, UPDS, orchestration and organization namespaces. Recovery/backup drills, production threat model and repository license decision remain OPEN / NOT RUN.


---

## Current issue and PR status overlay — 2026-12-15

This overlay supersedes earlier issue/PR snapshots above where they conflict. Historical issue descriptions and audit findings remain preserved.

### Open issues
| Issue | Current status | Closure condition |
|---|---|---|
| #14 VEL v0.2 meta-model | OPEN / PARTIAL | Extension/profile contract, diff/patch semantics, conformance fixtures and compatibility tests |
| #15 VEL canvas | OPEN / NOT IMPLEMENTED | Canonical JSON editing UI, typed ports, round-trip and usability tests |
| #16 VEL physical card kit | OPEN / PROPOSAL ONLY | Printable kit, QR identity pilot and measured scan report |
| #17 VEL adapters | OPEN / RESEARCH ONLY | Compatibility matrices, loss reports, version/license records and round-trip examples |
| #18 VEL program board | OPEN / COORDINATION | Close only after #14–#17 have evidence-based dispositions |
| #69 EKTA Universe Phase 0–1 | OPEN / PARTIAL | Clean-clone recovery, restore drill, coverage metrics and governed publish lifecycle |
| #156 Universal LocalOS 0.2 | OPEN / NOT IMPLEMENTED | IndexedDB adapter/migration, atomic restore, integrity/quota tests and browser validation |
| #214 Concept archive recovery | OPEN / BLOCKED | Original files, hash verification, collision review, provenance/license and intake CI |
| #235 Main branch protection | OPEN / ADMIN ACTION | Enable and verify PR-only changes, exact-head CI, stale-approval dismissal and force-push/deletion restrictions |

### Current open pull requests
- **#241:** Draft Dropbox knowledge intake and retention contract. Leave untouched until its design and security review are complete.
- **#244:** Offline dependency inventory. It is not a complete lockfile or offline distribution; leave untouched while active.

### Closed/superseded tracking
- **#246:** CLOSED as duplicate of #235; #235 is the canonical branch-protection tracker.
- **#217:** CLOSED as completed after atlas reconciliation.
- **PR #7:** CLOSED without merge; missing archive source is tracked by #214.
- **PR #25:** CLOSED without merge; superseded by merged PR #92; license/ownership restrictions remain.
- **PRs #245, #247, #248:** MERGED after exact-head CI success; see the active-work register and completion audit for SHAs and workflow runs.

Do not close an issue merely because documentation or a proposal exists. Require its stated acceptance evidence.
