# HES-SK-006 — Hardware Verification and Measurement

**Version:** 0.1.0 · **Mode:** PLAN_ONLY · **Risk:** HIGH

## Objective
Translate requirements into a safe, repeatable verification procedure and assess evidence without overstating certainty.

## Inputs
Requirements and revisions; design configuration; test article identity; test limits; instruments; calibration records; environmental conditions.

## Procedure
1. Map each requirement to inspection, analysis, simulation, test or demonstration.
2. Define setup, fixture, instrumentation, calibration status and measurement uncertainty.
3. Specify operating conditions, sample size, duration, pass/fail thresholds and stop limits.
4. Review hazards and approve the procedure before energizing or applying stimuli.
5. Record test article serial/revision, firmware, configuration and environmental conditions.
6. Capture raw data and unmodified instrument outputs.
7. Process data with versioned scripts; retain raw-to-derived lineage.
8. Evaluate uncertainty, repeatability, outliers and deviations.
9. Compare results with acceptance criteria and identify uncovered requirements.
10. Have an independent reviewer assess critical evidence.

## Outputs
Verification matrix; procedure; setup diagram; raw data; analysis; uncertainty budget; deviation report; evidence index.

## Verification
Evidence is traceable to exact hardware/software revisions and calibrated setup. Missing calibration or incomplete raw data blocks a verified claim.

## Stop conditions
Unsafe procedure; out-of-calibration instrument; unknown test article; exceeded limit; incomplete raw data; requirement not testable.
