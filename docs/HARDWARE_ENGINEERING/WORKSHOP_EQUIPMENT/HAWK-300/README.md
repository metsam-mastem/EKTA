# EKTA HAWK-300 — Modular Hot-Air Rework Station

**Record ID:** HES-WORKSHOP-HAWK300-001  
**Revision:** 0.2 — donor inspection and verification baseline added  
**Status:** PRE-BUILD; Rev 0.2 inspection/requirements package added; physical build NOT STARTED; electrical validation NOT RUN  
**Parent:** EKTA Hardware & Embedded Systems Engineering (HES)  
**Related work:** [Workshop equipment research](../README.md) and [market scan 2026-12-16](../HEATER_SOLDERING_STATION_MARKET_SCAN_2026-12-16.md)

## 1. Purpose

Develop a repairable, modular hot-air tool for electronics rework and controlled component removal, maximizing reuse of a donor household hair dryer while replacing or adding safety-critical parts where needed.

The current donor configuration supplied by the owner is:
- One complete household hair dryer.
- Motor reported as AC; exact motor topology, voltage, rated speed, insulation class and fan curve are **not yet verified**.
- A multimeter is available; no calibrated temperature instrument or electrical-safety analyzer has been confirmed.
- Target is an expandable modular platform; “300 W class” is a design target only, not a measured or approved heater rating.

## 2. Scope and exclusions

In scope:
- Donor-appliance inspection and component identification.
- Cold-side blower reuse feasibility.
- Replaceable heater cartridge concept.
- Temperature sensing, airflow interlock, independent over-temperature protection and cooldown behavior.
- Mechanical enclosure, handpiece, stand and replaceable nozzle concept.
- BOM, provenance, source register, verification plan and future revision gates.

Out of scope for this revision:
- A mains wiring diagram, live mains construction instructions or an approved heater winding design.
- Selecting an unknown hair-dryer heater coil by appearance or assuming its rating.
- Treating the donor plastic shell as a hot-zone enclosure.
- Claiming ESD safety, calibrated temperature, thermal uniformity, electrical compliance or production readiness.
- Using a microcontroller as the sole protective device.

## 3. System architecture

Air path (conceptual):
1. Protected ambient-air inlet and removable dust screen.
2. Donor blower/motor retained on the cool side, subject to identification and inspection.
3. Flow-transition duct and mechanically retained thermal barrier.
4. Replaceable, fully enclosed heater cartridge with suitable high-temperature electrical insulation.
5. Type-K temperature sensor positioned for representative outlet measurement.
6. Metal nozzle interface with guarded, replaceable nozzles.
7. Independent stand and hot-surface protection.

Control and protection domains:
- User interface and temperature setpoint.
- Heater regulation controller.
- Independent thermal cutout / thermal fuse.
- Airflow-proving interlock that inhibits heating when flow is absent or inadequate.
- Sensor-open/short fault handling.
- Emergency stop and controlled cooldown.
- Protective bonding/earthing and overcurrent protection designed and verified by a qualified person.

The blower, heater cartridge and controller are separate replaceable modules. No wiring or component ratings are finalized until the donor motor and heater are identified.

## 4. Design targets — not validated specifications

| Attribute | Revision 0.1 target | Evidence state |
|---|---|---|
| Heater class | 300 W class, expandable architecture | PROPOSED; actual rating TBD |
| Temperature indication | Closed-loop sensing with independent reference check | PROPOSED |
| Airflow | Independently adjustable or characterized | PROPOSED; blower curve TBD |
| Motor | Reuse donor motor if suitable | REPORTED AC; topology/rating TBD |
| Nozzles | Replaceable metal interface | PROPOSED |
| Handpiece envelope | Approx. 200–230 mm overall | CONCEPT ONLY |
| Controller enclosure | Approx. 200 × 120 × 80 mm | CONCEPT ONLY |
| Heater housing envelope | Approx. 30–40 mm outside diameter; length 50–80 mm | CONCEPT ONLY; thermal/mechanical review required |
| Temperature range | Not assigned in this revision | TBD after sensor, heater, airflow and calibration review |
| Duty cycle | Not assigned | TBD after thermal testing |

Do not interpret the envelope dimensions as toleranced manufacturing drawings. Actual geometry must be derived from measured donor parts, insulation thickness, airflow requirements, clearances and temperature limits.

## 5. Donor-part policy

Potentially reusable after inspection:
- Blower wheel and motor assembly, only if identified and proven suitable for cool-side service.
- Intake grille, fasteners, brackets and selected metal parts.
- Switches and cable only if ratings, condition and insulation are verified; replacement is preferred for safety-critical wiring.
- Housing parts only in cool, non-structural, non-hot-zone locations after temperature/flammability review.

Do not reuse by default:
- Unknown or damaged heater coil.
- Brittle, heat-discolored or cracked wiring.
- Household plastic shell near the heater/nozzle.
- Thermal cutout with unknown trip rating or history.
- Any component whose markings, rating or insulation condition cannot be established.

## 6. Required new safety-critical items

- Heater cartridge and ceramic/mica insulation with documented temperature and electrical ratings.
- High-temperature wire, terminals, strain relief and guarded connectors selected for the actual design.
- Independent thermal fuse/cutout.
- Suitable overcurrent protection and protective enclosure.
- Type-K sensor and compatible signal conditioning.
- Airflow proving device or validated interlock.
- Metal enclosure and protective-earth bonding where required by the final electrical architecture.
- Emergency stop, stable stand and nozzle guard.
- External calibrated temperature reference and access to electrical safety testing.

A multimeter is useful for preliminary continuity and resistance checks only; it cannot certify insulation resistance, leakage current, protective-earth fault performance or thermal protection.

## 7. Engineering decisions

| ID | Decision | Rationale | State |
|---|---|---|---|
| HAWK-ADR-001 | Keep blower, heater and controller as separate modules | Repairability and independent verification | PROPOSED |
| HAWK-ADR-002 | Do not assume donor heater is reusable | Unknown rating/age/insulation; failure can cause fire or shock | ADOPTED |
| HAWK-ADR-003 | Place blower on cool-air side | Protect motor and bearings from heater radiation/conduction | PROPOSED |
| HAWK-ADR-004 | Use independent thermal cutout and airflow interlock | Software-only protection is insufficient | REQUIRED DESIGN GATE |
| HAWK-ADR-005 | Treat 300 W as a target, not a component selection | Actual thermal performance depends on air mass flow, heater and losses | ADOPTED |
| HAWK-ADR-006 | Preserve market scan PR #255 and extend its existing workstream | Avoid duplicate PRs and parallel indexes | IMPLEMENTATION CHOICE |

## 8. Revision 0.1 deliverables

- [Design and concept dimensions](DESIGN_AND_DIMENSIONS.md)
- [BOM and donor-part assessment](BOM_AND_REUSE_ASSESSMENT.csv)
- [Safety and verification plan](SAFETY_AND_VERIFICATION.md)
- [Source register](SOURCE_REGISTER.md)
- [Rev 0.2 donor inspection and measurement record](REV02_DONOR_INSPECTION_AND_MEASUREMENT.md)
- [Rev 0.2 system requirements and verification matrix](REV02_SYSTEM_REQUIREMENTS_AND_VERIFICATION.md)
- [Concept poster (editable SVG)](assets/HAWK-300-CONCEPT-POSTER.svg)

![EKTA HAWK-300 concept poster](assets/HAWK-300-CONCEPT-POSTER.svg)

## 9. Acceptance gates and current state

| Gate | Acceptance evidence | Current state |
|---|---|---|
| Donor identification | Clear label photos, motor/coil markings and measured geometry | NOT RUN |
| Airflow characterization | Calibrated/appropriate flow measurement across intended nozzle range | NOT RUN |
| Heater selection | Manufacturer datasheet, insulation and power ratings | BLOCKED |
| Thermal control | Independent reference calibration and fault tests | NOT RUN |
| Electrical safety | Insulation, leakage and protective-earth tests by qualified person | NOT RUN |
| Mechanical safety | Guard, stand, strain relief and hot-surface review | NOT RUN |
| Functional rework | Repeatable test on sacrificial PCB with documented process | NOT RUN |

No prototype is authorized for mains energization by this dossier. Revision 0.2 requires donor measurements and specialist review before any detailed mechanical release or power-stage design.
