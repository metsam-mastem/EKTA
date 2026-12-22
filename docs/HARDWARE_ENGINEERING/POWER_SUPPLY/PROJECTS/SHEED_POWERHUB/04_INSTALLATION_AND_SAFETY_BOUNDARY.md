# 04 — Installation, Safety and Compliance Boundary

## 1. Hazard classification

| Hazard | Examples | Required engineering controls |
|---|---|---|
| Electric shock | 230 V AC input, UPS output, exposed terminals | Enclosed construction, protective barriers, correctly coordinated protection, verified PE and professional commissioning |
| Fire / overheating | Overloaded circuits, undersized conductors, loose terminals, blocked airflow | Load and conductor calculation, rated terminals, torque control, thermal design and inspection |
| Stored energy | UPS batteries, DC bus capacitors | Manufacturer-approved isolation/discharge procedures and verification before service |
| Arc / short circuit | DC branch fault, battery fault, accidental tool contact | Suitable DC-rated protective devices, interrupt rating and fault-current analysis |
| Burns | Soldering station, hot components, resistors and power devices | Physical separation, thermal monitoring and controlled work area |
| Unexpected energization | Remote switching, UPS backfeed, automatic restart | Isolation strategy, lockout/tagout procedure where applicable, clear state indication and manual safe disconnect |
| EMI / ground loop | Audio and measurement equipment | Correct PE architecture, cable segregation and measured noise validation; never defeat PE |

## 2. Non-negotiable boundary

This repository document does not provide instructions for wiring or assembling 230 V AC mains circuits. The following must be designed, selected, installed, inspected and commissioned by a qualified electrician familiar with the applicable French installation rules:
- Building circuit selection and any new circuit installation.
- AC single-line diagram and protective-device coordination.
- RCD/RCCB/RCBO, overcurrent and surge protection selection.
- PE continuity, earthing, polarity, fault-loop and insulation verification.
- Mains enclosure, barriers, conductor routing, terminal selection and torque.
- AC/DC supply mains input wiring and UPS fixed-wiring integration.
- Commissioning tests and documentation.

Do not work on energized mains circuits. Do not open the building distribution board. Do not improvise isolation transformers, neutral/PE bonds or protective-earth connections. Do not use a software relay as the sole emergency disconnect.

## 3. France / standards research gate

The AFNOR information page states that the NF C 15-100 series published in 2024 is the reference for new installations and extensions/modifications from September 2025, while also explaining the relationship with regulatory citations and the prior edition. Applicability is context-dependent; the qualified designer must identify the exact applicable parts, edition and legal obligations for the installation and work scope.

The standards index in this project is not a conformity assessment. Obtain current normative texts through lawful channels and document the exact clauses/editions used by the responsible professional. Do not reproduce copyrighted standards text.

## 4. DC low-voltage work boundary

A low nominal voltage does not automatically make a circuit safe: batteries and large capacitors can deliver high fault current and cause burns/fire. Before any DC prototype or installation:
- Confirm source output range, isolation classification and manufacturer instructions.
- Use a current-limited source for initial bench work.
- Fit branch protection matched to conductor and load.
- Verify polarity before connection.
- Use keyed, touch-safe connectors with documented current ratings.
- Secure conductors against abrasion, pull-out and accidental contact.
- Keep DC wiring physically separated from AC and sensitive signal wiring as required.
- Record expected fault behavior and safe isolation method.
- Stop on unexpected heating, smell, smoke, unstable output, arcing or unexplained current.

No DC branch is approved for construction until its load, cable, connector and protective device have been reviewed.

## 5. Audio and measurement equipment

- Preserve protective earth on Class I equipment.
- Do not create a separate “audio earth” by disconnecting PE.
- Use manufacturer-approved power supplies and connection methods.
- Diagnose ground loops using signal-path and equipment documentation, not by defeating safety earth.
- Validate conducted/radiated noise and ground potential differences with suitable instruments and safe methods.
- Avoid connecting grounded oscilloscope probe clips to floating or mains-referenced nodes unless a specifically reviewed rated measurement setup is used.

## 6. UPS integration

A plug-in UPS serving plug-in equipment is distinct from a UPS integrated into fixed wiring. Any fixed-wiring integration, bypass, neutral switching, PE behavior, backfeed prevention and protective coordination must be professionally designed. Do not connect UPS output to a building outlet or another source. Do not exceed manufacturer load, runtime, temperature or battery limits.

## 7. Required professional deliverables

Before construction, obtain:
- Site survey and circuit schedule.
- Approved AC single-line diagram.
- Protective-device coordination and conductor schedule.
- Earthing/PE and bonding verification plan.
- Enclosure, segregation, ingress and thermal design.
- UPS integration decision and manufacturer documentation.
- Commissioning and periodic inspection records.
- Applicable standards/market compliance assessment where required.

## 8. Stop-work conditions

Stop and isolate through the approved safe procedure if there is unexpected heating, odor, smoke, crackling, arcing, unstable voltage, repeated protective-device operation, damaged insulation, exposed conductors, water ingress, battery swelling or uncertainty about circuit identity. Do not repeatedly reset a tripping protective device without diagnosis.