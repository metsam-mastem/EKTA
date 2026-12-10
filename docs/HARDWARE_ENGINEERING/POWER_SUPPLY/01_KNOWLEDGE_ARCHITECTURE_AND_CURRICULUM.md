# PESA 01 — Knowledge Architecture and Competency Curriculum

## Competency progression
| Level | Competency | Exit evidence |
|---|---|---|
| L0 | Electrical literacy, units, symbols, safe measurement | Interpret low-voltage circuit and instrument limits |
| L1 | Ohm/Kirchhoff laws, networks, RC/RL, power and energy | Hand calculations checked against measurement |
| L2 | AC, RMS, impedance, rectification and semiconductor basics | Explain rectifier/filter waveforms and device limits |
| L3 | Linear supplies, transformer, filtering, regulation and thermal loss | Design and test protected low-voltage linear supply |
| L4 | Switching states, inductor/capacitor energy, PWM and duty ratio | Derive and verify ideal buck/boost relations |
| L5 | CCM/DCM, ripple, losses, stresses and control basics | Reviewed DC-DC design dossier |
| L6 | Isolated topologies, magnetics, compensation, EMI and thermal | Simulation with tolerance/corner analysis |
| L7 | PCB, DFM/DFT, reliability, safety and production test | Traceable prototype and verification report |
| L8 | Digital power, GaN/SiC, resonant, multiphase, PFC and bidirectional | Reproducible research note and reviewed design study |

## Prerequisite map
Mathematics (algebra, trigonometry, calculus, differential equations, complex numbers) supports circuit analysis and control. Physics (electromagnetism, heat transfer, semiconductor physics) supports devices, magnetics and thermal design. Measurement science supports every verification claim. PCB/layout and EMC knowledge become critical as switching edge rates, power density and frequency rise.

## Science modules
1. SI units, dimensional analysis, significant figures and uncertainty.
2. Charge, current density, electric field, potential and energy.
3. Resistance, capacitance, inductance and constitutive relationships.
4. Kirchhoff laws and network theorems.
5. First/second-order transient response and time constants.
6. AC steady state, phasors, impedance and power factor.
7. Magnetic circuits, flux, reluctance, Faraday and Ampère laws.
8. Semiconductor junctions, switching, gate charge and parasitics.
9. Thermal resistance, transient thermal impedance and heat flow.
10. Feedback, transfer functions, poles/zeros, gain/phase margin and stability.

## Mathematical model contract
Every equation must define symbols, units, assumptions, validity domain and limiting cases. Dimensional analysis is mandatory. Ideal equations must be followed by non-ideal corrections and omitted effects.

Examples: capacitor energy E = 1/2 C V²; inductor energy E = 1/2 L I²; inductor law v = L di/dt for constant L; capacitor law i = C dv/dt for constant C; ideal buck CCM Vout = D Vin; ideal boost CCM Vout = Vin/(1-D); efficiency η = Pout/Pin with measurement boundary and operating point stated.

Buck/boost relations are ideal CCM references, not component-sizing instructions. DCM, losses, parasitics, control limits and real devices alter behavior.

## Learning-unit contract
Each unit contains objectives, prerequisites, definitions, diagrams, physical explanation, derivations with units, solved example, learner exercise, manufacturer evidence, simulation/calculation artifact, safety-classified build activity, assessment rubric, misconceptions, revision history and reviewer.

## Assessment and coaching
Assess conceptual explanation, analytical calculation, design judgment, measurement competence and evidence quality. A numeric answer without assumptions, units and method is incomplete. A simulator screenshot without model provenance is not verification. Coaching loop: predict → calculate → select → simulate → document expected behavior → approved experiment → raw data → compare → explain deviation → correct → retest.