# HAWK-300 Revision 0.2 — Donor Inspection & Measurement Record

**Status:** PRE-BUILD / DE-ENERGIZED INSPECTION ONLY  
**Revision:** 0.2-draft  
**Purpose:** Convert the concept envelope into measured geometry and an evidence-backed donor assessment. This document does not authorize mains testing, heater operation, or modification of the donor appliance.

## 1. Known inputs

| Item | Current record | Evidence |
|---|---|---|
| Donor | One complete household hair dryer | Owner statement |
| Motor | Reported AC | Owner statement; exact type/rating unknown |
| Meter | Multimeter available | Owner statement |
| Target | Modular, expandable HAWK-300 | Design intent only |
| Power class | 300 W class | Target only; not a measured rating |
| Calibrated temperature instrument | Not confirmed | Must be acquired/borrowed before thermal validation |
| Electrical safety analyzer | Not confirmed | Required for qualified electrical safety assessment |

## 2. Safety boundary

1. Keep the donor unplugged and tagged **DO NOT ENERGIZE** throughout this inspection.
2. Do not open, probe, discharge, bypass, or modify any mains-connected circuit as part of this worksheet.
3. Do not touch internal conductors or assume an unplugged appliance is free of stored electrical energy. If internal access is required, a qualified appliance/electrical technician must make it safe first.
4. Do not apply power to the donor motor or heater to identify them.
5. Do not use the donor heater coil in a prototype merely because it fits mechanically.
6. Stop if there is cracked insulation, carbon tracking, melted plastic, corrosion, unknown splices, or a damaged cord/strain relief.
7. This record supports mechanical identification only; it is not an electrical-safety certificate.

## 3. External identification record

| Field | Record |
|---|---|
| Manufacturer / brand | TBD |
| Model | TBD |
| Rating-label voltage | TBD |
| Rating-label frequency | TBD |
| Rating-label total input power | TBD |
| Protection class / symbols | TBD |
| Serial / production code | TBD |
| Label photograph filename | TBD |
| Overall donor length × width × height | TBD |
| Cord condition / visible damage | TBD |
| External shell condition | TBD |

Photograph the complete appliance, rating plate, air inlet, outlet, nozzle attachment, switch positions, and any visible damage. Preserve original image files and record their filenames; do not infer missing label values.

## 4. Mechanical measurement worksheet

Use a ruler or caliper on accessible, de-energized external/mechanical parts only. Record units and instrument resolution.

| ID | Measurement | Value | Unit | Tool / resolution | Photo reference |
|---|---|---:|---|---|---|
| M-01 | Donor overall length | | mm | | |
| M-02 | Maximum body width | | mm | | |
| M-03 | Maximum body height | | mm | | |
| M-04 | Air inlet opening width/diameter | | mm | | |
| M-05 | Outlet opening inner diameter | | mm | | |
| M-06 | Outlet collar outer diameter | | mm | | |
| M-07 | Outlet collar engagement length | | mm | | |
| M-08 | Nozzle attachment interface | | mm | | |
| M-09 | Stand/contact footprint | | mm | | |
| M-10 | Accessible mounting-hole spacing | | mm | | |

Do not measure internal heater clearances until a qualified person has made the appliance safe and approved the inspection method.

## 5. Donor reuse decision matrix

| Component | Candidate use | Evidence needed | Current decision |
|---|---|---|---|
| Motor/blower | Cool-side airflow module | Exact motor type, rating, insulation condition, fan integrity, thermal limits, airflow characterization by qualified test setup | HOLD |
| Fan wheel | Air mover | Cracks, balance, hub integrity, material/temperature limits | HOLD |
| Inlet grille/filter | Removable intake protection | Mechanical fit, cleanability, pressure drop and guard adequacy | CONDITIONAL |
| External plastic shell | Cool-side cosmetic cover only | Material identity, temperature limits, flame/heat review | DO NOT APPROVE YET |
| Heater coil | None until fully identified | Exact part rating, insulation system, construction, independent review | REJECT BY DEFAULT |
| Switches/cord | Not assumed reusable | Markings, rating, condition, insulation and strain-relief review | REPLACE / HOLD |
| Fasteners/brackets | Mechanical reuse | Corrosion, strength, temperature suitability | CONDITIONAL |
| Thermal cutout | Independent protection only if new/identified | Exact trip rating, tolerance, life, mounting and datasheet | NEW CERTIFIED PART PREFERRED |

## 6. Required evidence before architecture freeze

- Complete rating-plate transcription and original photos.
- Donor model and manufacturer manual or parts diagram, if obtainable.
- Motor manufacturer/model markings and datasheet, if identifiable without unsafe probing.
- Fan-wheel dimensions and condition.
- Measured external mechanical interface dimensions.
- A qualified assessment of whether the blower can be retained as a safe isolated airflow subsystem.
- A separately sourced, documented heater cartridge and thermal protection architecture; no improvised heater winding.
- Defined intended operating temperature/airflow envelope based on target components and nozzle geometry.

## 7. Next revision gates

| Gate | Exit evidence | State |
|---|---|---|
| G0 — Donor identity | Rating plate + photos | OPEN |
| G1 — Mechanical survey | Completed M-01…M-10 | OPEN |
| G2 — Blower feasibility | Datasheet + qualified assessment + airflow test plan | BLOCKED |
| G3 — Heater module selection | Documented cartridge + insulation + thermal cutout datasheets | BLOCKED |
| G4 — Electrical safety architecture | Reviewed design by qualified electrical engineer | BLOCKED |
| G5 — Cold mechanical mock-up | Fit/clearance/retention review without heater power | NOT STARTED |

## 8. Owner capture checklist

- [ ] Photograph donor from all sides.
- [ ] Photograph the complete rating label in focus.
- [ ] Record all model and rating text verbatim.
- [ ] Record M-01 through M-10 where externally accessible.
- [ ] Photograph visible motor/fan/heater markings only if already safely exposed by a qualified technician.
- [ ] Do not energize the donor or loose motor.
- [ ] Keep original photos and measurement notes with this record.

**Release rule:** HAWK-300 Rev 0.2 remains a documentation and cold-mechanical-inspection phase until all safety-critical unknowns have evidence-backed dispositions.
