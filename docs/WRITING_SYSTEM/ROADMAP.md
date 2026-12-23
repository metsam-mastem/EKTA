# Writing Intelligence Roadmap

## Delivery stages

| Stage | Deliverable | Acceptance gate | Status |
|---|---|---|---|
| S0 | Policy, style, bidi, workflow, references and templates | Human review of scope and precedence | INITIAL DRAFT |
| S1 | Conservative lint and unit tests | CI passes on current PR head | PENDING CI EVIDENCE |
| S2 | Repository-wide link/heading/encoding audit | Report only; no automatic edits | PROPOSED |
| S3 | Canonical terminology integration | Schema/owner crosswalk approved | PROPOSED |
| S4 | Persian orthography and spelling adapter | Authoritative source + license + offline test | PROPOSED |
| S5 | English spelling/grammar adapter | Versioned profile + false-positive evaluation | PROPOSED |
| S6 | Bidi rendering harness | Screenshot evidence for supported renderers | PROPOSED |
| S7 | Document continuity and contradiction checks | Evaluated against curated fixtures | PROPOSED |
| S8 | Editor/CLI/API integration | Stable interface and regression suite | PROPOSED |
| S9 | Document lifecycle registry and validator | Unique identity, valid paths/statuses, review metadata and evidence-gated validation | INITIAL IMPLEMENTATION; CI PENDING |

## TEIR loop

Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate.

Repeat only when a measurable deviation exists. Do not iterate cosmetically without acceptance criteria. Each cycle records baseline, finding, fix, regression test, result and remaining risk.

## First implementation priorities
1. Confirm the current GitHub Actions run on the latest PR head.
2. Verify Python test discovery and linter behavior in CI.
3. Review the initial glossary against EKTA's existing canonical terminology sources.
4. Select and document an authoritative Persian orthography reference; do not claim Academy compliance before this.
5. Add render captures for GitHub Markdown and the supported EKTA web workbench.
6. Add link and heading checks in report-only mode before making any rule blocking.

## Exit criteria for a usable v1
- CI passes on the exact release commit.
- Core rules, templates and references are reviewed.
- The linter has tests for protected content and known false positives.
- Bidi fixtures have recorded results for declared target renderers.
- Existing EKTA terminology and documentation governance are reused rather than duplicated.
- All known limitations and unsupported languages are explicit.

## Lifecycle governance implementation boundary

The first document registry covers only Writing System documents. It reuses the repository lifecycle vocabulary and does not claim complete repository-wide documentation coverage. Status promotion is manual; a successful lint run does not make a document `APPROVED` or `VALIDATED`. `VALIDATED` requires a PASS result tied to an exact 40-character commit SHA. Review deadlines produce warnings and require a human decision.

## Non-goals for v1
- Automatic rewriting of user documents.
- Guaranteed semantic contradiction detection.
- Claiming universal grammar correctness.
- Requiring cloud APIs or heavyweight language models.
- Treating all Arabic-script languages as Persian.
