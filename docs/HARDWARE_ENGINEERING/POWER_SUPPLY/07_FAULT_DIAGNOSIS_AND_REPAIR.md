# PESA 07 — Fault Diagnosis and Repair Engineering

## Diagnostic discipline
Repair begins with safe isolation and evidence capture, not indiscriminate replacement. Preserve condition, markings, orientation, board revision, symptoms and failure history. Do not energize an unknown or visibly damaged assembly.

## Fault taxonomy
Input path (connector, fuse, switch, protection, inrush, rectifier); startup (bias, UVLO, controller enable); switching stage (MOSFET/IGBT, driver, current sense, snubber); magnetics (winding, insulation, saturation, core); secondary (rectifier, synchronous switch, output capacitor, load); feedback (divider, reference, optocoupler, compensation); protection (OCP/OVP/UVP/OTP/SCP); thermal/mechanical (solder fatigue, connector, interface, airflow); EMI/layout (return discontinuity and parasitic coupling).

## Evidence-first workflow
1. Identify equipment, revision, ratings and service documentation.
2. Isolate energy sources; discharge and independently verify stored energy.
3. Inspect and photograph before disturbing.
4. Check shorts/opens with a suitable unpowered method.
5. Trace power path and control supply from schematic or evidence.
6. Verify component identity and datasheets; ambiguous parts remain ambiguous.
7. Form ranked hypotheses with supporting/contradicting evidence.
8. Select the least hazardous discriminating test.
9. Record raw readings, instrument/setup and uncertainty.
10. Replace only after root-cause analysis; inspect collateral damage.
11. Re-test protections and operating envelope under controlled conditions.
12. Record repair, replaced parts, remaining uncertainty and disposition.

## Symptom hypotheses
| Symptom | Candidate causes, not conclusions | Discriminating evidence |
|---|---|---|
| No output | Input path open, startup failure, protection latch, short | Unpowered continuity/short checks; controlled rail checks |
| Pulsing/restart | OCP, UVLO, overload, feedback instability, thermal | Startup waveform and fault-state evidence |
| High ripple | Capacitor degradation, loop instability, layout, load dynamics | Bandwidth-controlled measurement and loop/model review |
| Overheating | Conduction/switching loss, saturation, thermal path, overload | Loss budget, current waveform, thermal map |
| Audible noise | Magnetostriction, burst mode, resonance, subharmonic behavior | Operating-state correlation and mechanical inspection |
| Fuse opens | Short, inrush, failed bridge/switch, protection coordination | Unpowered isolation and schematic review; never bypass fuse |

A repair is not validated merely because output voltage appears. Verify load range, regulation, ripple, transient response, protection and thermal behavior for the equipment class. If full testing is unavailable, state the limited scope and mark remaining tests NOT RUN.