# EKTA Traceability Integration Contract

**Document ID:** EKTA-JRP-INT-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — no canonical promotion adapter implemented

## Existing canonical authorities

RealityProbe is a producer of scoped assessment reports and run observations. It must not create parallel canonical records.

| Concern | Existing EKTA authority | RealityProbe responsibility |
|---|---|---|
| Claim identity and semantics | `schemas/claim.schema.json` | Accept an optional reference to an existing claim |
| Evidence event | `schemas/evidence.schema.json` | Collect transient observations and provide promotion candidates |
| Traceability relation | `schemas/traceability-link.schema.json` | Suggest links; do not mint canonical links automatically |
| Lifecycle and ID semantics | `docs/TRACEABILITY_MODEL.md` | Respect revision, status, provenance and ID allocation rules |
| Validation | `tools/validate_traceability.py` | Provide report and promotion candidates to canonical validator |

## Promotion preconditions

A run observation can be proposed for canonical evidence only when:
1. the subject resolves to one or more stable canonical IDs;
2. the exact 40-character Git revision is known;
3. the execution environment and method are recorded;
4. status is one of PASS / FAIL / NOT_RUN / BLOCKED;
5. the observation has a stable artifact/log locator or digest;
6. secrets and sensitive content are excluded or redacted;
7. an EKTA-EVT ID has been allocated under the namespace governance process;
8. the candidate passes the existing evidence schema;
9. an appropriate traceability link is generated and validated.

The 0.1.0 MVP does not meet every promotion precondition and therefore does not write canonical evidence records.

## Independence model

The claim producer, probe operator and reviewer are separate logical roles. The same agent may orchestrate a run, but it cannot approve its own claim solely by emitting a PASS. Independent review is required for consequential, release-blocking or high-risk claims.

## Integration sequence

```text
JARYAN Agent / Human / CI
        |
        v
RealityProbe Assessment Request
        |
        v
Read-only Probes + Run Observations
        |
        v
Scoped Verdict + Report
        |
        v
Promotion Candidate (not automatic)
        |
        v
EKTA Claim/Evidence/Traceability Schemas
        |
        v
Existing EKTA Validator + Review
        |
        v
Canonical Git Records
```

## Explicit non-goals

- no parallel claim or evidence registry;
- no unreviewed allocation of EKTA-CLM / EKTA-EVT / EKTA-TRC identifiers;
- no automatic promotion from a runtime PASS to canonical VERIFIED;
- no mutation of EKTA canonical records from the 0.1.0 CLI;
- no bypass of existing EKTA governance, validators or review.
