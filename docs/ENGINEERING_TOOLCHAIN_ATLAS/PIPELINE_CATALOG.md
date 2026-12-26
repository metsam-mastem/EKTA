# Engineering Toolchain Pipeline Catalog

## Shared execution contract

All pipelines consume a versioned task manifest and emit an immutable run manifest. The runner resolves tools only from an approved adapter registry; it never invokes arbitrary shell text embedded in a catalog record.

Common gates: schema validation, input existence/hash, license and source policy, platform compatibility, resource limits, workspace isolation, approval policy, output validation and provenance capture.

| Pipeline ID | Inputs | Main stages | Outputs | Critical gates |
|---|---|---|---|---|
| ETP-CAD-001 | Requirements, parameters, references | Parametric model, constraints, neutral export, geometry validation | Native project, STEP, STL/3MF, DXF, model report | Units, coordinate frame, topology, design review |
| ETP-DWG-001 | Approved model, drawing standard | Views, dimensions, tolerances, annotations, sheet checks | PDF, SVG, DXF, drawing source | Revision, scale, units, GD&T review |
| ETP-CAE-001 | CAD, material, loads, boundary conditions | Cleanup, mesh, solver, convergence, sensitivity | Mesh, solver deck, results, report | Model assumptions, mesh quality, solver convergence |
| ETP-CAM-001 | Approved geometry, machine/stock/tooling | Setup, toolpath, postprocess, backplot | G-code, setup sheet, simulation evidence | Machine envelope, postprocessor, collision review, operator approval |
| ETP-RE-001 | Images/scans, calibration references | Capture, registration, filtering, segmentation, mesh, CAD reconstruction | Point cloud, mesh, reconstructed CAD, deviation report | Calibration, scale, uncertainty, source rights |
| ETP-MET-001 | Instrument readings, calibration certificate | Normalize, compensate, uncertainty budget, compare | Measurement dataset, calibration record, conformity report | Traceability, environmental conditions, uncertainty |
| ETP-ADD-001 | CAD/mesh, printer profile, material | Repair, orient, support, slice, estimate | 3MF, G-code, build report | Material/profile match, machine envelope, operator approval |
| ETP-LNX-001 | Source, lockfiles, build config | Configure, compile, test, static analysis, package | Build artifacts, logs, hashes, SBOM | Dependency provenance, sandbox, test result |
| ETP-KALI-001 | Written scope, lab target, test plan | Passive discovery, bounded probes, analysis, evidence, cleanup | Findings, packet/log evidence, report | Authorization, isolation, rate limits, no out-of-scope targets |

## Reverse-engineering quality gates

1. Preserve raw capture and its hash; never overwrite it with denoised data.
2. Record sensor, lens, scan mode, scale reference, calibration and environmental conditions.
3. Separate measured points from interpolated or inferred geometry.
4. Record registration residuals, point density, mesh repair operations and uncertainty.
5. Compare reconstructed geometry against independent measurements or known reference dimensions.
6. Do not label reconstructed CAD as dimensionally validated without a recorded tolerance evaluation.

## CAM execution boundary

Toolpath generation and G-code review may be automated. Machine motion, spindle/laser/heater actuation, homing and job start are separate privileged actions. The initial adapter profile is export-only; physical execution remains blocked pending machine-specific safety validation and operator approval.

## Kali/Linux execution boundary

Kali tools are classified by purpose and risk, not merely by distribution membership. Network and application testing must run against owned assets or explicitly authorized lab targets. Credential cracking, exploit execution, wireless injection and destructive tests are disabled by default and require explicit scope, rate limits and approval. Evidence capture must avoid collecting unrelated secrets or personal data.
