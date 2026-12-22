# PESA 08 — Practical Project Sequence

Every project requires a brief, risk classification, BOM, schematic, calculation sheet, test plan, evidence folder and post-test review.

| ID | Project | Learning outcomes | Initial boundary |
|---|---|---|---|
| PESA-LAB-001 | Passive rectifier and RC filter | Waveforms, ripple, diode and capacitor behavior | Isolated low-voltage AC source or function generator |
| PESA-LAB-002 | Adjustable linear regulator | Pass-device loss, current limit, thermal analysis | Current-limited isolated low-voltage DC |
| PESA-LAB-003 | Buck calculation and simulation | CCM states, duty, ripple, L/C sizing | Simulation first |
| PESA-LAB-004 | Low-voltage buck prototype | Gate drive, switching waveforms, layout, efficiency | Low-energy input, current-limited and reviewed |
| PESA-LAB-005 | Boost converter study | Step-up behavior, current stress, control/transients | Simulation and low-energy prototype |
| PESA-LAB-006 | Programmable bench supply architecture | CV/CC, sensing, UI, protection and calibration | Modular low-voltage architecture |
| PESA-LAB-007 | Electronic load | MOSFET SOA, thermal design, current control | Low-voltage low-energy source |
| PESA-LAB-008 | Battery charger controller study | CC/CV, termination, temperature and fault management | Simulation/evaluation board; no raw pack experiments |
| PESA-LAB-009 | Isolated converter design study | Flyback/forward/bridge, transformer, feedback | Simulation and paper design; no mains prototype |
| PESA-LAB-010 | Power-supply failure analysis | Evidence, fault tree, root cause, repair validation | De-energized equipment until safety review |

## Project deliverable
Problem statement and measurable requirements; prior-art/source review; topology decision and alternatives; calculations with units/assumptions; component candidates/datasheets; schematic/revisions; simulation manifest/results; hazard analysis/test procedure; BOM/assembly/inspection; raw measurements/uncertainty; verification matrix; deviation/root-cause analysis; revision decision and lessons learned.

## First sequence
Start with PESA-LAB-001 and 002 using known isolated low-voltage sources and a multimeter. Introduce oscilloscope measurements only after probe grounding, bandwidth, ratings and safe connection are understood. Switching prototypes require demonstrated calculations, expected waveforms and a review gate.