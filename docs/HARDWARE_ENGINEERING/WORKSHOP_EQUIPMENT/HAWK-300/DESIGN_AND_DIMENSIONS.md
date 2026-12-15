# HAWK-300 — Design and Concept Dimensions

**Status:** CONCEPT ONLY — no fabrication release  
**Revision:** 0.1  
**Reference:** [Project charter](README.md)

## 1. Exploded assembly order

Rear/cool-air side to front/hot-air side:

| Item | Module | Function | Reuse policy |
|---:|---|---|---|
| 01 | Intake grille / dust screen | Prevent large debris entering blower | Donor grille only if undamaged and cleanable |
| 02 | Blower and motor | Supply process air | Donor candidate; identify topology and rating first |
| 03 | Cool-side transition duct | Align flow and mechanically join modules | New or inspected metal part |
| 04 | Thermal break and insulated support | Reduce heat transfer to blower, wiring and grip | New, documented high-temperature material |
| 05 | Enclosed heater cartridge | Convert electrical power to heat | New, rated assembly preferred; no unknown open coil |
| 06 | Temperature sensor | Measure representative outlet/process temperature | New Type-K sensor and compatible instrumentation |
| 07 | Nozzle coupling | Retain replaceable nozzle | Metal, mechanically locked and guarded |
| 08 | Nozzle | Shape airflow at the workpiece | Replaceable metal accessory |
| 09 | Outer handpiece shell / grip | Protect user from hot parts | New heat-resistant structure; donor plastic only after material/temperature qualification |
| 10 | Stand and controller enclosure | Safe parking, controls and status | Independent metal stand; controller enclosure separately designed |

## 2. Functional cross-section

```text
AMBIENT AIR
   │
   ▼
[GUARDED INTAKE] → [BLOWER / MOTOR] → [FLOW TRANSITION]
                                          │
                                          ▼
                               [THERMAL BREAK + INSULATION]
                                          │
                                          ▼
                                  [ENCLOSED HEATER]
                                          │
                                [TYPE-K SENSOR ZONE]
                                          │
                                          ▼
                                  [METAL NOZZLE]
                                          │
                                          ▼
                                    WORKPIECE

Independent protection chain:
AIRFLOW PROOF ─┐
SENSOR FAULT ──┼──> HEATER INHIBIT / HARDWARE CUTOUT
THERMAL CUTOUT ┤
EMERGENCY STOP ┘

On stop: heater disabled first; blower cooldown remains active
only while the control system and power architecture can safely support it.
```

This is a functional architecture, not an electrical wiring schematic. It deliberately omits mains wiring, heater winding dimensions and component values until ratings and safety design are established.

## 3. Concept envelope

| Assembly | Initial envelope | Tolerance status |
|---|---:|---|
| Handpiece overall length | 200–230 mm | Illustrative only |
| Heater housing outside diameter | 30–40 mm | Illustrative only |
| Heater cartridge housing length | 50–80 mm | Illustrative only |
| Controller enclosure | 200 × 120 × 80 mm | Illustrative only |
| Nozzle interface | Interchangeable metal coupling | Interface not dimensioned |
| Stand | Independent, stable metal support | Geometry TBD |

The values are placeholders from the concept discussion, not measured donor dimensions. Do not cut, drill, wind, wire or order parts from this table.

## 4. Views required for the fabrication release

A future revision must contain:
- Front, side, top and rear orthographic views.
- Section A–A through blower, thermal break, heater and nozzle.
- Exploded assembly with item balloons and fastener schedule.
- Nozzle interface drawing and retention detail.
- Handpiece grip temperature/clearance review.
- Controller enclosure layout, cable entry and protective-bonding points.
- Sheet-metal flat patterns and bend allowances only after material/thickness selection.
- Tolerance stack and inspection dimensions.

## 5. Donor measurement worksheet

Record values from the actual unpowered donor; do not infer them from product photos.

| Measurement | Value | Method / evidence |
|---|---|---|
| Manufacturer/model/rated voltage/power | TBD | Rating label photo |
| Motor type and markings | TBD | Clear motor photo/datasheet |
| Fan outside diameter and width | TBD | Caliper/ruler, photo with scale |
| Blower outlet dimensions | TBD | Caliper/ruler, photo with scale |
| Heater former dimensions | TBD | Visual inspection only; do not energize |
| Existing thermal cutout markings | TBD | Marking photo/datasheet |
| Cable and switch ratings | TBD | Markings and condition |
| Housing material marking | TBD | Molded resin code, if present |
| Mass of donor subassemblies | TBD | Scale |

## 6. Mechanical design constraints

- Keep the motor, bearings, switchgear and ordinary wire on the cool side.
- Provide a continuous, mechanically retained airflow path; avoid loose insulation fibers.
- Prevent direct line-of-sight radiation from the heater to the grip and plastic parts.
- Use positive mechanical retention for the heater cartridge and nozzle; friction fit alone is not an acceptance criterion.
- Guard hot metal surfaces and provide a stable stand that cannot tip under hose/cable load.
- Provide strain relief at every moving cable/handpiece interface.
- Do not use 3D-printed PLA or unknown plastic as a hot-zone structural component.
- Design for disassembly and replacement of blower, heater cartridge, sensor, nozzle and control module.
