# PESA 05 — Simulation, Measurement and Verification

Simulation predicts a model under declared conditions. It does not prove hardware safety, manufacturability, EMI compliance or physical performance.

## Simulation manifest
Record design revision and input hashes; simulator/version/solver; model and library identity/license; initial conditions, timestep and tolerances; input voltage, load, temperature, frequency and parasitics; analysis type; warnings, convergence issues, unsupported behaviors and output hashes.

Consider startup/shutdown, steady state, input/load extremes, line/load steps, short/open/overload behavior, tolerances and temperature corners. For closed-loop converters assess loop gain/phase and stability over the declared operating envelope.

## Measurement system
Define the measurand first. Record instrument manufacturer/model, local asset ID, probe/accessory, bandwidth, attenuation, calibration status, sample rate, resolution, uncertainty, fixture, grounding and connection diagram.

Never connect an earth-referenced oscilloscope ground clip to a floating or mains-referenced node unless the setup is explicitly designed and reviewed for that connection. Use appropriately rated differential/isolated equipment and qualified procedures.

## Core measurements
- DC accuracy and line/load regulation.
- Ripple/noise with declared bandwidth, probe method and grounding.
- Startup/shutdown overshoot, undershoot and timing.
- Load transient response and recovery.
- Input/output power and efficiency at named operating points.
- Switching-node/gate waveforms using rated probes and safe methods.
- Temperature rise and thermal steady state.
- Protection thresholds and fault response.
- EMI pre-compliance where appropriate; pre-compliance is not certification.

## Uncertainty and traceability
Preserve raw captures immutably. Derived plots/calculations reference source hashes and scripts. Record instrument limits, calibration, environment, uncertainty and repeatability. Distinguish resolution from accuracy.

## Verification matrix
Each requirement maps to tests with method, setup, acceptance criterion, result, evidence, reviewer and state: PASS, FAIL, NOT RUN or BLOCKED. Test evidence applies only to the exact revision tested. Changed hardware invalidates affected results until rerun or justified impact analysis.

## Correlation and release
Compare predicted and measured behavior under matched conditions. Quantify deviation, identify omitted parasitics/model error/instrument loading/layout effects, update the model and rerun. No release based only on simulation. A release dossier includes requirements traceability, schematic/PCB/BOM, firmware, simulation, manufacturing, test, calibration, safety/compliance review, deviations and limitations.