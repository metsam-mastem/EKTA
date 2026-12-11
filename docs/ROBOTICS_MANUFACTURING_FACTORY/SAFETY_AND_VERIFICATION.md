# RIMF Safety, Security and Verification

## Risk classification

Every operation is classified before execution: information-only; offline design; offline simulation; non-invasive inspection; controlled bench test; machine/robot motion; energy/process operation; production release. The risk assessment defines required controls and competent review.

## Mandatory controls

- Default to read-only and plan-only.
- Separate simulation, build, flash, energize, move, production and publish capabilities.
- Enforce explicit target identity, allowlisted workspace, timeout, cancellation, audit trail and approval token.
- No arbitrary command execution from model output.
- Imported CAD, meshes, scripts, toolpaths, robot descriptions, firmware and datasets are untrusted inputs.
- Verify emergency stop, protective stop, interlocks, guarding, speed/force limits and safe-state behavior using appropriate independent procedures.
- Network loss, model failure, sensor dropout and compute overload must not defeat safe stop behavior.
- Protect credentials, industrial network secrets and personal data; do not commit secrets or raw sensitive telemetry.
- Evaluate cybersecurity of remote access, ROS/DDS, PLC networks, gateways and update paths.
- Apply manufacturer instructions and applicable jurisdictional standards; standards applicability and current editions require source verification.

## Standards research targets

Investigate applicability and current editions of ISO 10218 series, ISO/TS 15066, ISO 12100, ISO 13849-1, IEC 62061, IEC 60204-1, ISO 9283, ISO 9409-1, ISO 23247, ISO 3691-4, ISO 10218-related collaborative guidance, IEC 62443 series and relevant machine-specific standards. This list is a research index, not a declaration of compliance or a complete legal assessment.

## Verification levels

- Model check: schema, topology, units, frames, constraints and assumptions.
- Analytical check: closed-form or independently calculated reference cases.
- Simulation check: solver convergence, sensitivity, coverage and reproducibility.
- Software check: unit, integration, SIL and static analysis.
- Hardware check: calibrated instruments, controlled fixtures, HIL and physical measurements.
- System validation: intended-use scenarios, environmental envelope, operator procedures and acceptance evidence.

## Evidence record

Record exact commit/revision, tool/model version, hardware revision, test procedure revision, environment, calibration, input hashes, raw outputs, derived outputs, uncertainty, warnings, failures, operator/reviewer and acceptance decision.

## Status vocabulary

Use PASS, FAIL, NOT_RUN, BLOCKED, UNKNOWN and NOT_APPLICABLE. A PASS requires an executed test and attached evidence. A proposed or simulated outcome cannot be marked as physical validation. Safety certification is never inferred from this knowledge base.
