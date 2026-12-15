# 03 — Preliminary BOM and Cost Model

**State:** BUDGETARY / NOT PROCUREMENT-READY  
**Currency:** EUR  
**Market assumption:** France / EU; supplier, VAT, shipping, availability and product revision must be rechecked.

## 1. Candidate bill of materials

| ID | Item | Preliminary specification | Budget range | Status / selection gate |
|---|---|---|---:|---|
| PH-MEC-001 | 19-inch rack | 18U, approx. 800 mm depth; verify dimensions and load rating | €300–700 | Estimate; site fit and floor load not checked |
| PH-PWR-001 | 24 V AC/DC supply | Industrial DIN-rail, nominal 24 V; 480 W is one candidate class | €140–230 | Candidate only; DC load schedule absent |
| PH-PWR-002 | 24→12 V converter | Regulated DC/DC, current and thermal rating from load schedule | €20–50 | Specification incomplete |
| PH-PWR-003 | 24→5 V converter | Regulated DC/DC; USB-C PD only with compliant PD implementation | €20–60 | Specification incomplete |
| PH-DCP-001 | DC branch distribution | Enclosed distribution, labeled terminals, rated busbars | €50–120 | Current/short-circuit rating TBD |
| PH-FUS-001 | Branch protection | Fuse holders / DC-rated protective devices and correctly selected fuses | €25–60 | Ratings must follow cable/load study |
| PH-AC-001 | AC enclosure and protective components | Complete design by qualified electrician | €200–450 | High uncertainty; not a wiring BOM |
| PH-PDU-001 | Rack PDU | Rated for input circuit and installation method | €50–150 | Must not be treated as circuit multiplier |
| PH-UPS-001 | UPS | Pure-sine candidate class around 1500 VA; watt rating and runtime TBD | €500–900 | Estimate; exact load/runtime not defined |
| PH-MON-001 | Energy/DC metering | Approved enclosed AC meter plus suitable DC sensors | €80–180 | Measurement ranges and isolation TBD |
| PH-CTRL-001 | Controller | ESP32 or equivalent for read-only telemetry | €20–60 | Optional; no safety function |
| PH-THM-001 | Thermal monitoring | Sensors, fans and alarms | €30–80 | Thermal model TBD |
| PH-CAB-001 | Cable and connectors | Segregated, rated cable/connectors and cable management | €100–220 | Cannot be finalized before layout |
| PH-MEC-002 | DIN rails and mounting | DIN rails, brackets, panels and barriers | €50–100 | Layout dependent |
| PH-LAB-001 | Labels | Durable circuit, branch and warning labels | €20–50 | Required before commissioning |

Ranges are rough planning allowances, not live quotes or a procurement list. Totals above have been recalculated from the individual line items; the envelope adds the installation/review allowance to the hardware/materials range. They may omit labor, taxes, shipping, certification, installation changes and contingency.

## 2. Cost envelope

| Cost group | Preliminary range |
|---|---:|
| Hardware and materials | €1,605–3,410 |
| Qualified installation / review allowance | €300–900 |
| **Indicative project envelope** | **€1,905–4,310** |

The earlier estimate is retained as a budgetary baseline only. A real quote requires a site survey, circuit decision, verified load list, selected UPS, rack dimensions and electrician's design.

## 3. Candidate supply reference

MEAN WELL XDR-480E-24 is one candidate for evaluation:
- Nominal output: 24 V DC, 20 A, 480 W.
- Input range: 85–264 V AC.
- Manufacturer datasheet reports 95.5% typical efficiency for the 24 V model and a typical power factor above 0.95 at 230 V full load.
- Datasheet reports overload, overvoltage and overtemperature protection and a droop-mode parallel function for the series.

This is a product-screening reference only. Confirm current revision, derating curve, installation clearances, wiring manual, certifications and application suitability before procurement. It is not selected as the final source because the DC load schedule is not complete.

## 4. Procurement gates

Do not purchase until:
1. Site circuit topology and electrician review are complete.
2. AC and DC loads are inventoried separately.
3. DC output voltage/current ranges and peak loads are validated.
4. Branch protection and conductor/connector coordination are calculated.
5. UPS watts and runtime are matched to named critical loads.
6. Rack, airflow, noise, dimensions and service access are confirmed.
7. Supplier quote, warranty, stock, delivery, VAT and exact part revision are checked.

## 5. Cost optimization

- Start with one correctly sized 24 V supply rather than buying multiple supplies for unverified redundancy.
- Keep high-power AC equipment on its approved AC supply; do not convert every load to DC.
- Defer 48 V, USB-C PD, advanced automation and battery expansion until actual demand justifies them.
- Use modular, replaceable DC/DC converters rather than custom converter design in the first iteration.
- Purchase the UPS only after measuring the critical studio load and selecting the required runtime.
- Keep monitoring read-only and use low-cost sensors only where their isolation and ratings are appropriate.