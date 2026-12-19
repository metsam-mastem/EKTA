# Claim, Check, Evidence and Verdict Data Model

**Document ID:** EKTA-JRP-DATA-0001  
**Version:** 0.1.0  
**Status:** PROPOSED contract

## Entity relationships

```text
Claim 1 --- N Check
Claim 1 --- N Evidence
Check N --- N Evidence (via evidence_refs)
Claim 1 --- 1 Verdict (per evaluation run)
EvaluationRun 1 --- N CheckResult
EvaluationRun 1 --- N Evidence
```

## Claim manifest

Minimum fields:
- `claim_id`: stable identifier within the project.
- `subject`: system, artifact or capability being assessed.
- `statement`: falsifiable proposition.
- `scope`: repository/path, revision and environment.
- `acceptance_criteria`: objects containing `criterion_id`, `check_id` and a supported `assertion`.
- `required_checks`: allowlisted probe/check identifiers.
- `created_at`: timestamp or source record locator.

Every acceptance criterion must map to a required check. The 0.1.0 implementation accepts only `directory_exists` for `filesystem.root_exists` and `git_metadata_available` for `git.repository_state`. This prevents a generic PASS from being promoted to VERIFIED without an explicit, supported criterion mapping.

A claim must be atomic enough to evaluate. Compound claims should be decomposed into independently testable subclaims.

## Check result

`PASS` means the check executed and its stated criterion was met.  
`FAIL` means the check executed and the criterion was not met.  
`NOT_RUN` means it was not executed.  
`BLOCKED` means a concrete prerequisite or policy prevented execution.

## Evidence record

Evidence must preserve:
- provenance (where it came from);
- collection method (how it was obtained);
- scope (what it actually covers);
- time and tool version;
- integrity digest where applicable;
- limitations and trust class.

A digest establishes byte-level identity relative to the hashed content; it does not establish source authenticity, correctness or independence.

## Verdict record

Verdicts:
- `VERIFIED`: all mandatory criteria were executed and satisfied with adequate evidence.
- `CONTRADICTED`: at least one decisive mandatory criterion failed.
- `PARTIAL`: some criteria were verified, but others remain unresolved or unexecuted.
- `UNVERIFIED`: no sufficient verification basis exists.
- `INCONCLUSIVE`: available observations conflict or do not determine the proposition.
- `BLOCKED`: execution could not proceed due to an explicit blocker.

These are not interchangeable with repository work statuses such as IMPLEMENTED or VALIDATED.

## Confidence and independence

Do not assign a numeric confidence score in MVP. Later scoring must define:
- evidence quality;
- directness to the claim;
- freshness;
- independence of collection;
- reproducibility;
- coverage of acceptance criteria;
- known sources of bias.

Repeated copies of one upstream source are one evidence lineage, not independent corroboration.

## Versioning

Schemas are versioned independently from tool releases. Breaking changes require migration notes and compatibility tests. Historical verdicts retain the schema and tool versions used at evaluation time.
