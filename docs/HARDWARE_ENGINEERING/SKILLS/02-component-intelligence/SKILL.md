# HES-SK-002 — Component Intelligence and Identification

**Version:** 0.1.0 · **Mode:** READ_ONLY · **Risk:** LOW to MEDIUM

## Objective
Identify candidate electronic components from markings, package, circuit context and authoritative documentation without promoting an unverified guess to canonical identity.

## Inputs
Photographs or markings; package dimensions; pin count; board context; measured passive characteristics if safely obtained; manufacturer or part-number clues.

## Preconditions
Use EID as the canonical identification workflow and semiconductor atlas for device-family knowledge. Preserve original image and source evidence. Do not probe energized circuits.

## Procedure
1. Record image quality, orientation, visible markings and board reference designator.
2. Determine package family and physical dimensions; retain uncertainty.
3. Parse marking strings into candidate manufacturer/part numbers.
4. Search manufacturer primary sources and exact datasheet revisions.
5. Compare pinout, package, electrical ratings, function and date/lifecycle codes.
6. Build a candidate matrix with supporting and contradicting evidence.
7. Check electrical limits and absolute maximum ratings from the exact source.
8. Record confidence and unresolved alternatives; do not infer identity from appearance alone.
9. Link the candidate to EID/semiconductor canonical records when verified.

## Outputs
Evidence-backed case record; candidate matrix; source references; pinout comparison; confidence and unresolved questions.

## Verification
A reviewer can reproduce the identity decision from retained markings, package data and manufacturer documentation.

## Stop conditions
Unreadable marking; multiple indistinguishable candidates; missing primary source; package/pinout conflict; unsafe measurement requirement.
