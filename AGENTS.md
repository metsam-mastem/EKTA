# EKTA Agent Operating Contract

This file defines repository-wide operating rules for human and automated contributors. It supplements, and does not replace, `GOVERNANCE.md`, `CONTRIBUTING.md`, the project charter, schemas, and subsystem-specific instructions.

## Authority and scope

1. The checked-in repository is the canonical project record. Chat history, model memory, generated summaries, and temporary tool state are non-canonical.
2. EKTA is an independent project. Do not import decisions, files, naming systems, or requirements from another project unless an explicit EKTA decision records the integration.
3. Before changing a subsystem, read its local README, governing architecture, schema, decision records, and tests.
4. Existing canonical IDs, taxonomy values, schemas, source records, implementations, evidence, and history are immutable unless a reviewed migration explicitly governs the change.

## Non-destructive change policy

- Add before replacing; extend before restructuring.
- Do not delete, bulk-move, rename, or silently rewrite existing content.
- Do not collapse distinct concepts or duplicate-looking records without a provenance-aware decision.
- When material is superseded, preserve it and record the successor, reason, date, and mapping.
- Keep changes scoped to EKTA. Never merge unrelated project repositories or workstreams.
- Prefer a feature branch and pull request. Do not merge a PR or alter protected/default branches without explicit owner authorization.
- Preserve open PRs and blocked work unless the owner explicitly directs otherwise.

## Knowledge and evidence integrity

- Distinguish `PROPOSED`, `RESEARCHED`, `VERIFIED`, `IMPLEMENTED`, `VALIDATED`, `NOT_RUN`, `BLOCKED`, and `DEPRECATED`; do not promote status without evidence.
- Every external claim should identify its source, version/edition, access date where relevant, and the exact claim or section it supports.
- Distinguish vendor statements, standards, academic research, reproducible tests, and independent validation.
- Never claim a test, audit, build, deployment, benchmark, legal review, or recovery drill passed unless the exact evidence is available.
- Mark unsupported, ambiguous, stale, and unresolved graph relationships explicitly.

## Engineering workflow

1. Inspect current branch, base SHA, working tree or remote tree, relevant docs, open PRs, and CI evidence.
2. State scope, invariants, affected paths, risks, and acceptance criteria.
3. Make the smallest additive change that achieves the objective.
4. Run the relevant validators and tests, or mark them `NOT_RUN` with the reason.
5. Review the diff for deletions, unintended renames, generated noise, secret exposure, broken links, schema drift, and scope leakage.
6. Record exact commit SHA, changed paths, test commands/results, and remaining blockers in the handoff.

## Quality gates

Use the sequence **Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate (TEIR)**.

A change is not complete until:
- schema and taxonomy contracts remain valid;
- IDs and references remain stable;
- documentation links and navigation are coherent;
- relevant tests and CI are evidenced;
- all deviations and limitations are recorded;
- preservation checks show no unintended deletions or renames.

Allowed evidence states: `PASS`, `FAIL`, `NOT RUN`, `BLOCKED`. A successful documentation-only change does not establish product-wide or production readiness.


## ECP 2.0 interaction and delivery protocol

For substantial research, engineering, repository, product and delivery tasks, use docs/HUMAN_AI_COLLABORATION/ECP_2.0/README.md and its operating runbook. ECP is a procedure layer, not a permission authority or autonomous runtime. The canonical Agent Task schema, orchestration/agents.yml, Plugin Orchestration and this repository contract remain authoritative. Maximum autonomy applies only within actual tool permissions, exact task scope and applicable approval gates. Preserve the repository's explicit owner-authorization requirement for canonical writes, protected branches, merges, releases and external side effects. Run python tools/validate_ecp.py and python -m unittest tests.test_ecp_validation -v and python -m unittest tests.test_ecp_adapter -v when changing the ECP package.
