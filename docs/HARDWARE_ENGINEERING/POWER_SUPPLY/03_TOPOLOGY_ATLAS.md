# PESA 03 — Power-Conversion Topology Atlas

## Classification axes
Classify by energy conversion (AC/DC, DC/DC, DC/AC, AC/AC), isolation, function (step-down/up/inverting/regulating/bidirectional), control mode, conduction mode, phase count and power range.

## Linear regulation
Series and shunt regulation, discrete pass elements and integrated linear regulators. Advantages include low switching noise and simple control in suitable conditions. Limitations include dissipation and efficiency when voltage drop/current are high.

## Non-isolated DC-DC
| Topology | Ideal relation / behavior | Design concerns |
|---|---|---|
| Buck | Vout = D Vin in CCM | Inductor ripple, switch/diode stress, control and layout |
| Boost | Vout = Vin/(1-D) in ideal CCM | Switch/diode stress, input current, output ripple and control plant |
| Inverting buck-boost | Vout = -D/(1-D) Vin in ideal CCM | Inverted rail, switch stress and pulsating currents |
| Non-inverting buck-boost | Step-up/down with preserved polarity | Mode transitions and control complexity |
| Ćuk | Inverting transfer with energy-transfer capacitor | Capacitor RMS current and coupled magnetics |
| SEPIC | Non-inverting step-up/down | Switch/diode stress and capacitor RMS current |
| Zeta | Non-inverting step-up/down | Inductor/capacitor stress and control/layout |
| Multiphase/interleaved | Parallel phase energy transfer | Current sharing, phase timing and thermal balance |

These are ideal CCM reference relationships. DCM, losses, parasitics, control limits and nonideal devices change behavior.

## Isolated DC-DC
Flyback: energy stored in magnetizing inductance in one interval and delivered in another; transformer, leakage energy, clamp/snubber, isolation and feedback are central. Forward: transformer transfers energy during switch on-time; reset mechanism, duty limit and secondary rectification matter. Two-switch forward has distinct switch stress/reset paths. Push-pull uses alternating primary drive; flux imbalance and switch voltage stress require control. Half/full bridge require dead time, shoot-through prevention, transformer flux and switching-loss analysis. LLC/resonant requires resonant tank, frequency control, gain curves and soft-switching analysis. Dual-active bridge enables bidirectional isolated conversion but introduces phase-shift and circulating-current trade-offs.

## AC-DC and PFC
Rectifier/filter front ends, passive/active PFC, boost PFC, bridgeless/totem-pole PFC and multi-stage AC-DC architectures. Mains-connected design is outside the initial learner build scope. Isolation, surge, inrush, fuse coordination, EMC, creepage/clearance and compliance review are mandatory workstreams.

## DC-AC and bidirectional conversion
Voltage/current-source inverters, half/full bridge, PWM modulation, dead-time effects, output filters, grid interaction and regenerative conversion. Grid connection and high-energy battery work are specialist high-risk domains.

## Required topology dossier
Each topology record must include operating states, current paths, timing diagram, ideal derivation, CCM/DCM boundary, non-ideal model, device stress, loss model, control transfer function where relevant, stability concerns, magnetics, layout constraints, thermal paths, EMI risks, fault modes, safe test approach, example design and source register.