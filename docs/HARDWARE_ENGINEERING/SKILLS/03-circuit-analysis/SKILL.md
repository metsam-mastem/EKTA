# HES-SK-003 — Circuit Analysis and Modeling

**Version:** 0.1.0 · **Mode:** ANALYZE · **Risk:** MEDIUM to HIGH

## Objective
Analyze a circuit from explicit topology and component data, state assumptions, and produce independently checkable calculations or simulation plans.

## Inputs
Schematic/netlist; component values and tolerances; supply conditions; load profile; operating modes; temperature range; datasheet revisions.

## Procedure
1. Validate topology, node names, reference directions and operating mode.
2. Classify linear/nonlinear, analog/digital/mixed-signal and steady/transient behavior.
3. Select an appropriate model and state its validity range.
4. Calculate DC operating points and first-order limits.
5. Analyze transient response, stability, ripple, bandwidth, noise or timing as relevant.
6. Apply tolerance, worst-case and sensitivity analysis.
7. Check component ratings, derating, thermal and fault conditions.
8. If simulation is required, pin simulator, model/library revisions, solver settings and input files.
9. Compare analytical and simulated results; explain deviations.
10. Define what bench measurement would validate the model.

## Outputs
Calculation notebook/report; assumptions; model references; rating checks; simulation manifest; verification proposal.

## Verification
Independent recalculation of critical equations, dimensional analysis, boundary-condition checks and comparison against a second method where practical.

## Stop conditions
Unknown topology; missing critical component data; model outside validity range; unstable or unsafe condition not bounded.
