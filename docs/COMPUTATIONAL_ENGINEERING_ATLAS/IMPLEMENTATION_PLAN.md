# CESA — Implementation Plan

| Milestone | Deliverable | Acceptance gate | Status |
|---|---|---|---|
| C0 | Scope, boundaries and source register | MUA/NCEA/UMSF boundaries preserved | IMPLEMENTED |
| C1 | Dependency-free 2D/3D geometry primitives | Deterministic unit tests and edge cases | IMPLEMENTED / NOT RUN in this change |
| C2 | Equivalent Rust geometry crate | Cargo tests and formatting | IMPLEMENTED / NOT RUN in this change |
| C3 | Coordinate-frame transforms and units | MUA-compatible frame IDs and explicit conventions | PARTIAL — Python units/frames added; Rust parity and MUA schema crosswalk pending |
| C4 | Curves, surfaces and mesh operations | Analytic fixtures and degeneracy tests | PROPOSED |
| C5 | Numerical methods and solver adapters | Reference solutions, convergence and error budgets | PROPOSED |
| C6 | Camera and photogrammetry pipeline | Calibration fixtures and reprojection thresholds | PROPOSED |
| C7 | Signal/radar pipeline | Synthetic I/Q fixtures, range/Doppler and detection metrics | PROPOSED |
| C8 | Physics and multiphysics simulation | Verification and validation plan per model | PROPOSED |
| C9 | GPU and distributed backends | CPU/GPU equivalence and benchmark evidence | PROPOSED |
| C10 | Workbench integrations | Reproducible import/export and application acceptance | PROPOSED |

## C3 implementation slice (Python)\n- `ekta_runtime.units`: seven-axis SI dimension vectors, explicit unit scales, finite quantities, explicit conversion, dimension-checked addition/subtraction, derived dimensions for multiplication/division.\n- Initial units: m, mm, km, kg, s, ms, rad, deg and dimensionless.\n- `ekta_runtime.frames`: explicit frame IDs, handedness, axis labels, coordinate-unit metadata, tagged points and directed source-to-target transforms.\n- Transform matrices map numeric source-frame coordinates to target-frame coordinates; callers must encode unit scaling and axis mapping in the matrix. No automatic frame graph, inverse, unit conversion or axis inference is claimed.\n- Tests specify metric conversion, incompatible dimensions, derived dimensions, angle conversion, finite-value rejection, frame identity checks and explicit metre-to-millimetre transform scaling.\n\n## Initial API contract
Python module: ekta_runtime.geometry. Rust crate: ekta-geometry.
- Vector components are finite IEEE-754 f64 values.
- 4x4 transforms are stored as four rows and multiply column vectors on the right: p' = M p.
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
6. Later geometry work adds scale-aware tolerances, degeneracy tests and property-based tests.

## TEIR
Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate.

The remote GitHub write workflow does not execute Python or Rust toolchains. Runtime tests are NOT RUN until GitHub Actions or a local checkout provides exact-head evidence.
