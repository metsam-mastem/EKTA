# CESA — Implementation Plan

| Milestone | Deliverable | Acceptance gate | Status |
|---|---|---|---|
| C0 | Scope, boundaries and source register | MUA/NCEA/UMSF boundaries preserved | IMPLEMENTED |
| C1 | Dependency-free 2D/3D geometry primitives | Deterministic unit tests and edge cases | IMPLEMENTED; CI evidence recorded on earlier head |
| C2 | Equivalent Rust geometry crate | Cargo tests and formatting | IMPLEMENTED; cargo test evidence recorded on earlier head; fmt gate pending |
| C3 | Coordinate-frame transforms and units | MUA-compatible frame IDs and explicit conventions | PARTIAL — Python unit/frame primitives only |
| C4 | Curves, surfaces and mesh operations | Analytic fixtures and degeneracy tests | PROPOSED |
| C5 | Numerical methods and solver adapters | Reference solutions, convergence and error budgets | PROPOSED |
| C6 | Camera and photogrammetry pipeline | Calibration fixtures and reprojection thresholds | PROPOSED |
| C7 | Signal/radar pipeline | Synthetic I/Q fixtures, range/Doppler and detection metrics | PROPOSED |
| C8 | Physics and multiphysics simulation | Verification and validation plan per model | PROPOSED |
| C9 | GPU and distributed backends | CPU/GPU equivalence and benchmark evidence | PROPOSED |
| C10 | Workbench integrations | Reproducible import/export and application acceptance | PARTIAL — browser-side demonstrator only |

## C3 implementation slice (Python)

- `ekta_runtime.units`: seven-axis SI dimension vectors, explicit unit scales, finite quantities, explicit conversion, dimension-checked addition/subtraction, derived dimensions for multiplication/division.
- Initial units: m, mm, km, kg, s, ms, rad, deg and dimensionless.
- `ekta_runtime.frames`: explicit frame IDs, handedness, axis labels, coordinate-unit metadata, tagged points and directed source-to-target transforms.
- Transform matrices map numeric source-frame coordinates to target-frame coordinates; callers must encode unit scaling and axis mapping in the matrix. No automatic frame graph, inverse, unit conversion or axis inference is claimed.
- Rust parity, frame-graph traversal, inverse transforms and MUA schema crosswalk remain incomplete.

## CESA Workbench

- Browser entry point: `/cesa` (served from `runtime/web/cesa.html`).
- Tools: 3D vector operations, SI unit conversion, uniform-scale-plus-translation 4x4 point transform, cubic Bézier sampling/plot, ray/plane intersection and a short-signal direct DFT magnitude demonstrator.
- Calculations run client-side in the browser. The workbench does not write canonical knowledge or call external services.
- The UI is a demonstrator, not a validated CAD/CAE, camera, radar, GPU or physical simulation environment.

## Initial geometry API contract

Python module: `ekta_runtime.geometry`. Rust crate: `ekta-geometry`.

- Vector components are finite IEEE-754 f64 values.
- 4x4 transforms are stored as four rows and multiply column vectors: p' = M p.
- Transform constructors include translation and scale; composition order is explicit.
- Bézier evaluation accepts a non-empty control-point sequence with consistent dimensions and parameter t in [0,1].
- Ray-plane intersection returns None for parallel/coplanar rays and behind-origin intersections.
- No implicit unit or coordinate-frame conversion occurs.

## Test strategy

1. Analytic identity, translation, scale, vector dot/cross and distance fixtures.
2. Bézier endpoint and midpoint fixtures.
3. Ray-plane hit, behind-origin, parallel and coplanar cases.
4. Reject NaN and infinity at construction boundaries.
5. Compare Python and Rust against shared fixtures before declaring parity.
6. Frontend validation and HTTP route tests for the browser workbench.
7. Later geometry work adds scale-aware tolerances, degeneracy tests and property-based tests.

## TEIR

Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate.

Do not mark a milestone PASS based solely on file creation. Runtime, frontend and route tests must run against the exact PR head. A successful parser or unit test does not establish physical validity.
