# Acceptance and Verification Matrix

## Status policy

Allowed values: PASS, FAIL, NOT_RUN, BLOCKED. A documented plan is not execution evidence. A passing schema check does not prove physical correctness or model validity.

| ID | Area | Acceptance test | Required evidence | Initial status |
|---|---|---|---|---|
| SG-01 | Ontology | Distinguish mathematical graph, plotted graph and diagram | Terminology review | NOT_RUN |
| SG-02 | Graph | Validate directed/weighted/multilayer/hypergraph examples | Test fixtures and invariant checks | NOT_RUN |
| SG-03 | Graph | Preserve unresolved and ambiguous relation states | Graph API/export tests | NOT_RUN |
| VE-01 | Vectors | Validate basis, dimension, units and frame declarations | MUA schema and transform tests | NOT_RUN |
| VE-02 | Fields | Check gradient/divergence/curl examples against analytic cases | Reproducible numerical tests | NOT_RUN |
| CV-01 | Visualization | Check chart choice, axes, units and uncertainty | Independent figure review | NOT_RUN |
| CV-02 | Accessibility | Test color-blind, monochrome and small-screen readability | Recorded accessibility review | NOT_RUN |
| SIG-01 | Sampling | Demonstrate aliasing and reconstruction boundaries | Synthetic signals and plots | NOT_RUN |
| SIG-02 | Spectrum | Reproduce PSD estimate with declared window/normalization | Script, data and expected tolerance | NOT_RUN |
| OSC-01 | Oscillator | Verify startup, steady-state, frequency and amplitude behavior | Simulation/bench report | NOT_RUN |
| OSC-02 | Resonator | Measure/estimate Q and bandwidth under stated loading | Calibrated test evidence | NOT_RUN |
| WG-01 | Waveguide | Validate cutoff/mode and dispersion against reference cases | Analytical/numerical comparison | NOT_RUN |
| WG-02 | Transmission line | Verify reflection coefficient, VSWR and matching calculations | Calculations and instrument evidence | NOT_RUN |
| EST-01 | Detector | Measure false alarm and detection probability | Ground-truth test dataset | NOT_RUN |
| EST-02 | Estimator | Check bias, RMSE, consistency and calibration | Monte Carlo/independent data | NOT_RUN |
| EST-03 | Predictor | Use time-ordered holdout and naive baseline | Reproducible benchmark | NOT_RUN |
| CTRL-01 | Control | Evaluate stability, robustness and sample-delay effects | Model and test evidence | NOT_RUN |
| INT-01 | Integration | Confirm shared MUA, graph, electronics and control contracts | Integration tests | NOT_RUN |
| DOC-01 | Documentation | Validate internal links and source metadata | CI/link checker report | NOT_RUN |

## Required execution record

Record repository commit, branch, environment, tool/solver versions, input hashes, model parameters, units, boundary/initial conditions, random seeds, tolerances, output hashes, deviations and reviewer.

## Release gate

No atlas subdomain may be labeled VERIFIED or VALIDATED until its relevant tests have executed and evidence is attached. Physical hardware work additionally requires electrical, RF/laser/acoustic and thermal safety review as applicable.
