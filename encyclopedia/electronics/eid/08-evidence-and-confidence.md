# Evidence, Provenance, Confidence and Decision Model

**ID:** EKTA-EID-POL-0001 · **Revision:** 0.1.0 · **Status:** PROPOSED

## Reuse EKTA evidence classes
- E0: unsupported assertion.
- E1: credible secondary source.
- E2: primary documentation.
- E3: reproducible test, trace or measurement.
- E4: independent corroboration.

This is not a universal probability score. A manufacturer datasheet is primary evidence for published specifications, not proof that a physical sample is genuine or functional.

## Evidence types
Direct visual observation; user statement; manufacturer marking guide; datasheet; package drawing; official product/lifecycle notice; authorized distributor; standards body; independent database; board-context observation; physical/electrical measurement; destructive analysis; expert review. Record method, provenance, limitations and source independence.

## Claim ledger
Each material claim needs claim ID, exact wording, subject/property, value/unit, evidence/source IDs, authority/type, revision/date, exact page/table/figure/section, conditions, limitations/conflicts, reviewer/date, status and rationale.

## Confidence states
UNIDENTIFIED; AMBIGUOUS; PROBABLE; HIGH_CONFIDENCE; VERIFIED; CONFLICT; BLOCKED.

Do not invent percentages such as 95% from model intuition. Numerical probabilities require a labelled benchmark, calibration method, class balance, error rates and out-of-distribution analysis.

## Separate dimensions
Marking transcription; manufacturer attribution; package; identity; datasheet applicability; authenticity; electrical health; application suitability. A high score in one dimension cannot compensate for a critical unknown in another.

## Candidate evaluation
Compare exact mark mapping, logo, package geometry, terminal count/pinout, device class, ratings, board topology, date/lot plausibility, suffix and revision. Do not double-count dependent sources: distributors copying one manufacturer feed are not independent corroboration; multiple AI models reading one image are not independent physical evidence.

## Critical contradiction
Wrong pin count, incompatible pinout, wrong device class, impossible package geometry or exact suffix mismatch prevents VERIFIED until resolved.

## Decision record
State conclusion/scope/status, supporting and contradicting evidence, rejected candidates, unresolved issues, reviewer/date/revision and triggers for reopening. New evidence may overturn a decision; preserve history and link superseding records.