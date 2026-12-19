# Verification Protocol and Verdict Semantics

**Document ID:** EKTA-JRP-VER-0001  
**Version:** 0.1.0  
**Status:** PROPOSED protocol

## Protocol

1. **Receive:** capture the exact claim and its author/source.
2. **Normalize:** rewrite as a falsifiable proposition without changing meaning.
3. **Decompose:** split compound claims into atomic subclaims.
4. **Scope:** pin subject, repository/path, revision, environment and time.
5. **Specify:** define acceptance criteria and decisive failure conditions before probing.
6. **Plan:** select only approved probes required by those criteria.
7. **Collect:** capture observations with provenance.
8. **Execute:** run approved tests; record exact commands and environment only when execution is explicitly authorized.
9. **Evaluate:** compare observations against criteria.
10. **Adjudicate:** issue the narrowest justified verdict.
11. **Record:** persist report, evidence references, limitations and tool versions.
12. **Retest:** after an authorized correction, create a new evaluation run; never overwrite the prior result.

## Check status versus claim verdict

| Layer | Values | Interpretation |
|---|---|---|
| Check result | PASS / FAIL / NOT_RUN / BLOCKED | Result of one check |
| Claim verdict | VERIFIED / CONTRADICTED / PARTIAL / UNVERIFIED / INCONCLUSIVE / BLOCKED | Aggregated result for one scoped claim |
| Repository workflow | PROPOSED / IMPLEMENTED / VALIDATED / NOT_RUN / BLOCKED / DEPRECATED | Lifecycle state of work |

## Aggregation rules

- Any decisive mandatory FAIL => CONTRADICTED.
- All mandatory checks PASS with adequate, current and scope-matched evidence => VERIFIED.
- Some mandatory checks PASS and at least one remains NOT_RUN/BLOCKED => PARTIAL.
- No adequate evidence and no decisive failure => UNVERIFIED.
- Mutually inconsistent observations with no resolution => INCONCLUSIVE.
- A policy or prerequisite prevents all meaningful execution => BLOCKED.

A missing check must never be treated as PASS. Optional checks cannot compensate for a failed mandatory criterion. A verdict is scoped to the claim, revision, environment and evaluation run.

## Evidence quality dimensions

Evaluate independently:
- relevance: does the evidence address the claim?
- directness: observation or indirect assertion?
- provenance: can origin and collection method be inspected?
- freshness: does it apply to the pinned revision/time?
- integrity: can content identity be checked?
- independence: is it genuinely separate from the claim producer?
- reproducibility: can the observation be repeated?
- completeness: does it cover all mandatory criteria?

## TEIR integration

`TEST → EVALUATE → IDENTIFY DEVIATION → CORRECT → RETEST → RE-EVALUATE`

RealityProbe owns measurement, evaluation and deviation recording. Correction belongs to the target engineering workflow and requires its own permission. Retesting creates a new immutable evaluation record.

## Reporting invariant

Never report PASS or VERIFIED without the exact evidence and criterion. A test report that lacks command, revision, environment, timestamp or output locator must disclose the missing fields and reduce its status accordingly.
