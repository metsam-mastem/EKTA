# Cross-Domain Integration Map

## 1. Shared dependency chain

Physical phenomenon → sensor/transducer → analog front end → sampling/clock → signal representation → detector/estimator/filter → state/model → controller/decision → actuator/display → verification evidence.

This is a common architecture pattern, not a mandatory pipeline for every system.

## 2. Cross-domain mapping

| Origin | Connected domain | Shared object/interface | Example |
|---|---|---|---|
| Graph theory | Network engineering | topology, path, flow | routing and power-grid analysis |
| Graph theory | EKTA knowledge model | canonical node, typed edge, provenance | concept/evidence graph |
| Graph theory | Signal processing | graph signal, Laplacian | sensor network smoothing |
| Linear algebra | Control | state vector, matrix operator | state-space model |
| Vector calculus | Electromagnetics | E/H fields, divergence/curl | Maxwell equations |
| Fourier analysis | Electronics | spectrum, transfer function | filter and oscillator design |
| Oscillators | Timing/synchronization | phase, frequency, jitter | clock generation |
| Resonators | RF/optics/acoustics | modes, Q, coupling | cavity and fiber systems |
| Waveguides | Communications | guided modes, propagation constant | RF and optical links |
| Estimation | Robotics | latent state, observations | localization and sensor fusion |
| Filtering | Control | noise rejection and delay | feedback measurement chain |
| Visualization | Decision engineering | data, scale, uncertainty | diagnostics and dashboards |

## 3. Architecture contracts

- Canonical mathematics: MUA/UMO.
- Canonical concept identity and semantic relations: EKTA concept registry and graph runtime.
- Signal data: typed time-series records with units, sample clock, provenance and quality flags.
- Simulation: explicit model, solver, boundary/initial conditions, tolerances and version.
- Visualization: renderer-independent specification; renderer output is derived.
- Estimation: state, observation, process/measurement noise and uncertainty contract.
- Control: plant/controller/sensor/actuator interfaces, sample timing, stability and safety constraints.

## 4. Candidate integration workflows

1. Graph topology → network flow simulation → bottleneck visualization → capacity decision.
2. Oscillator design → transient/spectral simulation → phase-noise analysis → tolerance review.
3. Waveguide model → modal/cutoff calculation → S-parameter measurement → validation.
4. Sensor acquisition → filtering → state estimation → robot localization → control.
5. Concept graph → graph metrics → coverage audit → evidence-backed taxonomy revision.
6. Measurement time series → anomaly detection → diagnostic hypothesis → physical inspection.

## 5. Non-duplication rules

Reuse MUA mathematical objects; existing electronics and control domains; graph runtime and explorer; shared source/provenance and test contracts. New specialist records should link to existing concept IDs rather than copying definitions. Do not add a new operational engineering domain or global relation predicate without governance review.
