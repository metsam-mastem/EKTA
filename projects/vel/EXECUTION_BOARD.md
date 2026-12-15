# VEL Execution Board

**Snapshot:** 2026-11-24  
**Program issue:** [#18](https://github.com/metsam-mastem/EKTA/issues/18)  
**Foundation PR:** [#10](https://github.com/metsam-mastem/EKTA/pull/10)

# VEL Execution Board

**Current snapshot:** 2026-12-15  
**Program issue:** [#18](https://github.com/metsam-mastem/EKTA/issues/18)  
**Canonical home:** `projects/vel/`  
**Current main:** `0f07fa28013d087829cd327fea8ec6519e9c0a17`

## Current foundation status

| Workstream | Current status | Evidence / boundary |
|---|---|---|
| VEL 0.1 foundation | INTEGRATED / CI PASS | PR #10 was closed without merge; the foundation was incorporated through merged PR #28. Schema, example, semantic validator and tests are on main. |
| VEL 0.2 meta-model hardening | OPEN / PARTIAL | Issue #14. v0.1 schema and semantic checks exist; extension namespace registry, model diff/patch contract and full positive/negative conformance fixtures remain incomplete. |
| Digital canvas | OPEN / NOT IMPLEMENTED | Issue #15. No VEL canvas editor is present; canonical JSON remains the source of truth. |
| Physical card kit | OPEN / PROPOSAL ONLY | Issue #16. Card catalog and print-kit proposal exist; no production-ready printable kit, QR identity pilot or measured scan report exists. |
| External adapters | OPEN / RESEARCH ONLY | Issue #17. Research register and selection guidance exist; compatibility matrices, loss reports and round-trip examples remain incomplete. |

## Historical verification ledger — 2026-11-24

| Check | Result | Evidence |
|---|---|---|
| VEL JSON Schema parse and example validation | PASS | Included in EKTA validation run 49601850256 |
| VEL semantic validator | PASS | `Validate VEL models` step in run 49601850256 |
| VEL unit tests | PASS | `Run unit and runtime tests` step in run 49601850256 |
| Current mainline full CI | PASS | [Run 49601850256](https://github.com/metsam-mastem/EKTA/actions/runs/49601850256), exact SHA `0f07fa28013d087829cd327fea8ec6519e9c0a17` |
| Browser canvas editing | NOT IMPLEMENTED | No editor implementation or interaction tests |
| Physical QR/card recognition | NOT RUN | No physical prototype or measured capture report |
| Adapter compatibility/round-trip tests | NOT IMPLEMENTED | Research register only |

**Maturity rule:** CI PASS applies to the v0.1 foundation and current repository validators. It does not promote the VEL language specification to APPROVED, nor does it validate the unimplemented workstreams.

## Next exit criteria

1. **#14:** publish v0.2 extension/profile rules, stable error codes, model diff/patch semantics, and positive/negative conformance fixtures; add backward-compatibility tests.
2. **#15:** implement a minimal browser canvas that edits canonical VEL JSON, enforces typed ports, preserves stable IDs, and round-trips import/export.
3. **#16:** publish a printable low-cost card set with stable IDs/QRs, then measure recognition under controlled lighting, angle, distance and occlusion.
4. **#17:** produce field/relationship compatibility matrices and loss reports for selected targets; round-trip only where semantics permit.
5. Update this board and the linked issue only when exact artifacts and tests exist.

---

## Historical snapshot — 2026-11-24

## Historical workstream status

| Workstream | Tracker | Status | Exit evidence |
|---|---|---|---|
| VEL 0.1 foundation | [PR #10](https://github.com/metsam-mastem/EKTA/pull/10) | DRAFT / REVIEW PENDING | Schema validation, unit tests, CI checks, maintainer review |
| Meta-model hardening | [Issue #14](https://github.com/metsam-mastem/EKTA/issues/14) | OPEN | Conformance fixtures, extension rules, diff/patch contract |
| Digital canvas | [Issue #15](https://github.com/metsam-mastem/EKTA/issues/15) | OPEN | Canonical JSON editing, typed-port enforcement, responsive usability evidence |
| Physical card kit | [Issue #16](https://github.com/metsam-mastem/EKTA/issues/16) | OPEN | Printable prototype, QR identity test, measured scan report |
| External adapters | [Issue #17](https://github.com/metsam-mastem/EKTA/issues/17) | OPEN | Mapping matrix, loss report, license/provenance record |

## Current verification ledger

| Check | Result | Evidence |
|---|---|---|
| Repository access and branch creation | PASS | GitHub repository metadata and branch ref |
| VEL files committed to feature branch | PASS | Commit history and PR changed-file list |
| Example JSON parses | PASS | Retrieved branch file and parsed JSON |
| Schema JSON parses | PASS | Retrieved branch schema and parsed JSON |
| Example endpoint/port/channel consistency | PASS | Deterministic structural inspection of all five connections |
| Python unit tests | NOT RUN | No local execution environment with GitHub network access |
| GitHub Actions | NOT RUN | No workflow runs or commit statuses returned at last inspection |
| Merge to main | NOT RUN | PR remains draft; no merge performed |

## Coordination rules

1. Keep the foundation PR isolated until schema and test gates have evidence.
2. Execute the four parallel workstreams independently.
3. Do not duplicate the canonical model in the canvas.
4. Preserve VEL and EKTA boundaries; VEL references EKTA stable IDs.
5. Do not copy third-party source code or assume that public visibility grants reuse rights.
6. Use PASS, FAIL, NOT RUN, and BLOCKED. Never convert missing evidence into PASS.
7. Update this board when a tracker changes state; this file is a snapshot, not a live GitHub API view.
