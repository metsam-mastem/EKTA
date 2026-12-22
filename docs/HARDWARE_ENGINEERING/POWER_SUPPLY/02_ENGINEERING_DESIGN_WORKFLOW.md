# PESA 02 — Engineering Design Workflow

## Requirements
Capture input nominal/min/max voltage, AC/DC and frequency, transients and source impedance; output rails, voltage/current range, continuous/peak power, sequencing; load profile and startup; regulation, ripple/noise bandwidth, transient limits, efficiency and standby power; isolation; environment; mechanical envelope; lifecycle/serviceability; cost/supply chain; destination market and compliance requirements. Unknown values remain UNKNOWN.

## Architecture selection
Compare topology candidates against input/output ratio, power, isolation, efficiency, transient performance, cost, EMI, thermal, complexity, component availability and serviceability. Record rejected alternatives, score weights and uncertainty.

## First-order sizing
Calculate worst-case duty-cycle range, ripple, peak/RMS currents, voltage stresses, startup/inrush and thermal dissipation. Use ideal equations only for initial estimates. Add non-ideal models, tolerances, derating and worst-case corners. Verify every critical component against exact manufacturer datasheet and operating conditions.

## Component selection
Record exact MPN, manufacturer, package, datasheet revision, lifecycle, operating limits, stress, derating rationale, thermal analysis, sourcing evidence and approved alternates. EID remains the identity authority. Do not select by visual similarity or marketplace title.

## Circuit and PCB
Review current and return paths, protection, control loop, sensing, startup/shutdown and fault behavior. PCB review includes high di/dt loop minimization, switch-node copper, gate-drive loop, Kelvin sensing, return-plane continuity, thermal path, creepage/clearance and EMI containment. Layout recommendations are topology/device-specific.

## Simulation
Record model origin/version, simulator/version, solver, timestep, tolerances, initial conditions, parasitics, temperature, input/load corners and outputs. Cover startup, steady state, line/load transients, fault cases and worst-case corners where models permit. Record convergence problems and unsupported behaviors.

## Prototype and bring-up
Before energizing: independent schematic/BOM/PCB review, polarity/short checks, component orientation, isolation review, instrument setup, current limit, safe source, barriers and stop conditions. Initial power-up is staged at a low-risk operating point. PESA does not authorize automatic energizing or device control.

## Verification and release
Map every requirement to method, setup, acceptance limit, measured result, uncertainty, evidence and reviewer. Release dossier includes design revision, BOM, fabrication outputs, assembly notes, firmware/configuration, test report, known limitations, safety/compliance review and change log.

## Change control
Each change identifies affected requirements, components, schematic, PCB, simulation, firmware, tests and evidence. Re-run impacted tests. A PASS never carries forward automatically when its underlying revision changes.

## Executable first-order calculation reference

EKTA runtime exposes `ekta_runtime.pesa_calculations.buck_ccm_first_order` for a single operating point. Inputs use SI units: volts, amperes, hertz, henries, farads and ohms. The result reports ideal duty cycle, output/input power estimate, loss estimate, inductor ripple, peak/valley/RMS current, a CCM boundary indicator and (when capacitance is supplied) an approximate output ripple.

For an ideal buck stage in CCM:

- Volt-second balance: `D = VOUT / VIN`.
- Inductor ripple: `ΔIL = (VIN − VOUT) × D / (fSW × L)`.
- Peak and valley: `IL,peak = IOUT + ΔIL/2`; `IL,valley = IOUT − ΔIL/2`.
- Triangular-ripple RMS estimate: `IL,rms = sqrt(IOUT² + ΔIL²/12)`.
- Approximate capacitor ripple: `ΔVOUT,pp ≈ ΔIL × (ESR + 1/(8 × fSW × COUT))`.

Example: VIN=12 V, VOUT=5 V, IOUT=2 A, fSW=100 kHz and L=100 µH produce D≈0.4167 and ΔIL≈0.2917 A peak-to-peak. With an assumed efficiency of 90%, POUT=10 W, PIN≈11.11 W and estimated loss≈1.11 W.

**Model limitations:** these equations are first-order educational estimates. The capacitor-ripple expression assumes triangular ripple and a simplified capacitor model; it excludes ESL, control-loop behavior, layout parasitics, switching transitions, dead time, semiconductor drops, magnetic loss, temperature, tolerances and operating-corner effects. The calculator does not select a controller or certify a design. Do not treat a CCM boundary result as proof that all operating corners remain in CCM. Compare against the selected controller datasheet and validated simulation before component release or energization.
