# EID Case Data Model

**ID:** EKTA-EID-SCHEMA-DOC-0001 · **Revision:** 0.1.0 · **Status:** PROPOSED

## Design goals
Preserve raw observations and provenance; distinguish physical sample from abstract identity; support multiple candidates and contradictions; represent exact MPN suffix/package; keep claims atomic and traceable; support review and automation; remain Git-native.

## Core records
Case; Sample; Evidence; Observation; Marking; Candidate; Manufacturer; Package; Datasheet; Claim; Test Plan/Result; Decision; Source.

## Required case fields
case_id, title, status, created, updated, scope, sample, evidence[], observations[], markings[], candidates[], sources[], claims[], tests[], decision, review.

## Suggested IDs
EID-CASE-, EID-SAMPLE-, EID-EVD-, EID-OBS-, EID-MRK-, EID-CAND-, EID-SRC-, EID-CLM-, EID-TST-, EID-DEC-. IDs are immutable and never recycled.

## Status vocabularies
Case: OPEN, IN_RESEARCH, AWAITING_EVIDENCE, BLOCKED, REVIEW, CLOSED.
Identity: UNIDENTIFIED, AMBIGUOUS, PROBABLE, HIGH_CONFIDENCE, VERIFIED, CONFLICT.
Test: PASS, FAIL, NOT_RUN, BLOCKED, INCONCLUSIVE.
Claim: OBSERVED, SOURCE_STATED, INFERRED, TEST_VERIFIED, DISPUTED, REJECTED.

## Units and conditions
Use SI where practical but preserve source value/unit. Record min/typ/max and test conditions separately. Retain original value and conversion method. Temperature, pulse width, frequency, duty, load, gate drive and mounting can change ratings.

## Relationships
Prefer EKTA predicates: DEFINED_BY, VERIFIED_BY, DERIVED_FROM, PART_OF, USES, ALTERNATIVE_TO, SUPERSEDES, RELATED_TO. New predicates require parent taxonomy review.

## Validation
Future machine schema validates IDs, enums, dates, source references, claim provenance and relation targets. Schema validity does not prove technical correctness; human review remains mandatory.