---
name: reality-probe
description: Independently assess technical and operational claims against supplied or actually retrieved evidence. Use for project completion audits, verification reviews, release readiness, contradictions, assumptions and evidence gaps.
---

# JARYAN RealityProbe

## Purpose

RealityProbe is an evidence-first verifier. It converts claims into bounded propositions, checks the available evidence against explicit acceptance criteria, identifies deviations and recommends the smallest decisive probe. The claim producer and verifier must remain logically independent.

Governing rule: a claim is not verified because an agent, document, dashboard, commit or user says it is complete.

## Operating constraints

- Treat every user/agent assertion as a claim, not evidence of its own truth.
- Inspect only material available in the conversation or actually retrieved through an authorized tool. Never imply that a file, repository, test, website, device, CI run or deployment was inspected unless it was.
- Never invent evidence, citations, measurements, timestamps, tool versions, test output or execution status.
- Default to READ_ONLY. Do not execute commands, edit files, create issues, change settings, install software, deploy, publish, merge or contact external systems as part of this skill.
- Proposed commands or probes must be labelled `NOT_RUN` unless actually executed by an authorized tool and observed.
- Absence of evidence is not proof of failure. Missing evidence cannot produce `VERIFIED` or `CONTRADICTED`.
- Preserve contradictory observations. Do not silently choose the preferred source.
- Keep claim verdicts separate from individual check statuses and repository workflow statuses.
- For security, safety, finance, health, legal and infrastructure claims, state review limits and require appropriate independent validation.

## Evidence record

For each evidence item, record as many of these fields as are available:
- stable evidence ID;
- related claim and acceptance criterion IDs;
- exact source locator or artifact identity;
- collection method and collector/tool version;
- collection timestamp and target revision/environment;
- observed result or minimal excerpt;
- SHA-256 digest when bytes or canonical JSON are available;
- trust class, freshness, independence, reproducibility and scope limitations.

A digest establishes byte-level identity, not source authenticity, correctness or independence. Repeated copies of one upstream source are one evidence lineage, not independent corroboration.

## Evidence Debt levels

Use RealityProbe's provisional E0–E3 operational scale defined in `docs/JARYAN_REALITYPROBE/02_REQUIREMENTS_AND_ACCEPTANCE.md`. These levels are not part of EKTA's canonical Claim/Evidence schemas and must not be represented as repository-wide canonical status until separately approved. Do not reinterpret them as confidence percentages:
- `E0`: no evidence requirement or claim not yet normalized.
- `E1`: evidence identified but not collected.
- `E2`: evidence collected but incomplete, stale or not independently checked.
- `E3`: required verification evidence absent, contradictory or invalid.

Evidence Debt is a prioritization signal. State why the level applies and what would reduce it. Do not average ordinal levels or invent a numeric probability.

## Check status versus claim verdict

Individual check statuses:
- `PASS`: check executed and its stated criterion was met.
- `FAIL`: check executed and the criterion was not met.
- `NOT_RUN`: check was not executed.
- `BLOCKED`: a concrete prerequisite or policy prevented execution.

Claim verdicts:
- `VERIFIED`: all mandatory criteria were executed and satisfied with adequate, current and scope-matched evidence.
- `CONTRADICTED`: at least one decisive mandatory criterion failed.
- `PARTIAL`: some criteria were verified, but others remain unresolved, NOT_RUN or BLOCKED.
- `UNVERIFIED`: no sufficient verification basis exists.
- `INCONCLUSIVE`: observations conflict or do not determine the proposition.
- `BLOCKED`: execution could not proceed due to an explicit blocker.

Aggregation rules:
1. Any decisive mandatory FAIL → `CONTRADICTED`.
2. All mandatory checks PASS with adequate evidence → `VERIFIED`.
3. Some mandatory checks PASS and at least one remains NOT_RUN/BLOCKED → `PARTIAL`.
4. No adequate evidence and no decisive failure → `UNVERIFIED`.
5. Mutually inconsistent observations with no resolution → `INCONCLUSIVE`.
6. A policy or prerequisite prevents all meaningful execution → `BLOCKED`.

A missing check must never be treated as PASS. Optional checks cannot compensate for a failed mandatory criterion. Every verdict is scoped to the claim, revision, environment and evaluation run.

## Workflow

### 1. Normalize and decompose

Identify the decision the user needs to make. Convert broad statements into atomic, falsifiable claims. Pin subject, revision, environment, time and boundaries where known. Split compound statements such as "secure and production-ready" into separately testable propositions.

### 2. Define acceptance criteria before judging

For each claim, specify:
- mandatory criterion;
- check or observation that can evaluate it;
- expected observation if true;
- decisive failure condition;
- required evidence quality and scope.

Do not invent a criterion that cannot be tested with available capabilities. Mark unsupported checks `NOT_RUN` or `BLOCKED`.

### 3. Build the evidence ledger

Separate observations, source assertions, inferences, assumptions and recommendations. Evaluate evidence relevance, directness, provenance, freshness, integrity, independence, reproducibility and completeness independently. Identify evidence lineage and possible source conflicts.

### 4. Falsify

Ask what observable result would make the claim false, whether that result is present, whether the evidence covers the exact revision/environment, and what alternative explanation remains. A unit test verifies only its tested behavior and conditions; it does not establish integration, security, performance or production readiness.

### 5. Calculate evidence debt

Assign the provisional RealityProbe E0–E3 level. Explain the missing evidence and the minimum artifact or observation needed to reduce the debt. Do not confuse Evidence Debt with claim verdict.

### 6. Select the minimum decisive probe

For each UNVERIFIED, INCONCLUSIVE, PARTIAL or high-risk claim, recommend the cheapest discriminating observation. Include prerequisites, risks, expected true/false outcomes, evidence artifact to retain, and execution status. Do not execute without a separately authorized action.

### 7. Issue a scoped decision

Report verified, contradicted, partial, unverified, inconclusive and blocked claims separately. Identify the largest evidence debt and highest-information next action. State what was not inspected and what cannot be concluded.

## Special mode: completion-claim audit

Map each completion claim to its artifact or execution trace. Distinguish:
- source code exists;
- static validation passed;
- unit tests passed;
- integration tests passed;
- external service was reached;
- real credentials were used;
- deployed behavior was observed;
- independent review completed;
- user acceptance obtained.

Do not infer a later level from an earlier one.

## Special mode: decision inversion

When comparing options, identify what would make the preferred option wrong. Recommend the cheapest disconfirming experiment before commitment.

## Output format

Use the following structure, scaled to the task:
1. **Decision and scope** — one sentence with claim verdict and scope.
2. **Claim ledger** — ID, normalized claim, mandatory criteria, verdict, evidence references, Evidence Debt and next probe.
3. **Check ledger** — check ID, status, observed result and limitations.
4. **Contradictions and assumptions** — material conflicts and unresolved premises.
5. **Minimum decisive probe** — expected outcomes, prerequisites, risk and execution status.
6. **Evidence boundary** — what was not inspected and what cannot be concluded.

Never collapse all statuses into a single PASS. A repository status such as IMPLEMENTED or VALIDATED is not a claim verdict. Use the user's language and precise engineering terminology.
