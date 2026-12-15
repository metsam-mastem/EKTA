# 02 — System Architecture

## 1. Functional block model

~~~mermaid
flowchart TB
  BLDG[Building electrical installation]
  SURVEY[Site survey + qualified electrical design]
  ACIN[Approved AC feed interface]
  ACP[Professionally designed AC protection and distribution]
  ZA[Workshop AC outlets]
  ZB[Studio AC outlets]
  ZC[Bedroom AC outlets]
  UPS[UPS for selected studio loads]
  PSU[Industrial AC/DC supply]
  ISO[DC main isolator]
  DCP[Protected DC branch distribution]
  R24[24 V DC loads]
  C12[24 V to 12 V DC/DC]
  C5[24 V to 5 V DC/DC]
  R12[12 V DC loads]
  R5[5 V DC loads]
  MON[Read-only monitoring]
  BLDG --> SURVEY --> ACIN --> ACP
  ACP --> ZA
  ACP --> ZB
  ACP --> ZC
  ACP --> UPS
  ACP --> PSU --> ISO --> DCP
  DCP --> R24
  DCP --> C12 --> R12
  DCP --> C5 --> R5
  MON -. measurements .-> ACP
  MON -. measurements .-> DCP
~~~

This diagram is a functional architecture only. It is not a wiring schematic, single-line diagram or installation instruction.

## 2. AC distribution domain

AC distribution is a separate, professionally engineered subsystem. Its design must account for the building's actual circuit topology, protective devices, conductor installation, prospective fault current, earthing, RCD/RCBO coordination, overcurrent protection, surge protection where applicable, enclosure, accessibility, labeling and local requirements.

Three usage zones do not automatically require three separate circuits. Conversely, if genuine circuit independence is required, each circuit must originate from an appropriately protected building distribution point and remain identifiable through the rack. A rack PDU fed from one outlet is still limited by that one upstream circuit, regardless of the number of sockets or switches on the PDU.

A qualified electrician must determine whether the existing supply can support the intended loads and whether additional circuits are required. No protective-device ratings or terminal wiring are specified here.

## 3. DC distribution domain

The low-voltage subsystem is conceptually:

    AC/DC source → DC main isolation → DC distribution → individually protected branches

Each branch must be designed as a coordinated set:
- Load operating range and maximum current.
- Conductor material, cross-section, length and temperature rating.
- Branch fuse or circuit protection and interrupt rating.
- Connector voltage/current rating and touch protection.
- Polarity keying and labeling.
- Reverse-polarity and transient protection where needed.
- Thermal dissipation and enclosure ventilation.
- Safe isolation and service access.

Do not assume the AC/DC supply's internal overload protection replaces branch protection. A short circuit on a long or small-gauge branch must be cleared without exceeding conductor, connector or source limits.

### Proposed logical branch identifiers

| Branch ID | Rail | Intended use | State |
|---|---|---|---|
| PH-DC-24-A01 | 24 V | LED lighting modules validated for 24 V | PROPOSED |
| PH-DC-24-A02 | 24 V | 24 V fans validated by nameplate | PROPOSED |
| PH-DC-24-B01 | 24 V | Low-voltage electronics / test fixtures | PROPOSED |
| PH-DC-24-B02 | 24 V | Controller and monitoring modules | PROPOSED |
| PH-DC-12-C01 | 12 V | Devices with a verified 12 V input | PROPOSED |
| PH-DC-05-C01 | 5 V | Embedded boards / USB loads via rated converter | PROPOSED |

The branch list is a naming proposal, not a pinout or approved circuit schedule.

## 4. Rail strategy

- **24 V DC:** candidate primary distribution rail for compatible fixed low-voltage loads. It is not a universal rail for every device.
- **12 V DC:** derive through a DC/DC converter with input range, output regulation, current, thermal and transient ratings matched to the selected loads.
- **5 V DC:** derive through a rated converter. USB-C Power Delivery requires a compliant PD source/controller and negotiated profiles; a bare 5 V converter is not a USB-C PD supply.
- **Audio:** retain manufacturer-approved supplies. If a custom low-voltage supply is later justified, use a separately engineered low-noise/isolated stage and validate noise, grounding and safety. Do not connect audio devices directly to the general 24 V bus.
- **48 V:** reserve only as a future design option. Do not populate it without a separate requirements and safety review.

## 5. Source and parallel operation

A single correctly sized DC supply is preferred for the initial design. Independent supplies must not be paralleled merely to increase current or redundancy. Parallel operation is allowed only where the exact manufacturer model documents the mode, wiring, derating, protection and current-sharing conditions. A redundant OR-ing architecture is a distinct design, not an informal parallel connection.

For the candidate MEAN WELL XDR-480E family, the manufacturer's specification describes a parallel function (droop mode) up to 1920 W with up to 3+1 units. This must not be interpreted as permission to parallel arbitrary supplies or as a complete redundancy design. Consult the current exact-model manual and have the resulting architecture reviewed.

## 6. UPS and power continuity

UPS should serve only a named critical-load group. It is not intended for soldering irons, workshop heaters, high-inrush tools or arbitrary motor loads unless specifically rated for them. The design must document:
- Exact output watt and VA capacity.
- Load power factor and inrush.
- Runtime at measured load.
- Battery chemistry, replacement and ventilation.
- Output waveform and transfer characteristics.
- Neutral/PE behavior and upstream/downstream protection compatibility.
- Bypass and maintenance isolation.

UPS integration into fixed wiring requires professional review. Do not improvise neutral switching, bonding or backfeed arrangements.

## 7. Physical packaging

Preliminary packaging assumption: 19-inch rack, 18U, approximately 800 mm depth. Final dimensions depend on equipment dimensions, cable bend radius, airflow, service clearances and floor loading.

Suggested functional zones, not a construction drawing:
1. Top: ventilation and temperature sensing.
2. Upper: low-voltage monitoring/control panel.
3. Middle: DC distribution, protected branch terminals and DC/DC converters.
4. Separate, enclosed AC distribution compartment designed by the electrician.
5. Lower: heavy UPS/battery equipment, subject to rack and floor loading.
6. Rear: segregated cable management and service access.

Maintain physical segregation between AC mains, SELV/PELV circuits, signal/audio wiring and battery wiring as required by the applicable design rules. Do not rely on labels alone where physical separation or barriers are required.

## 8. Monitoring and control

Initial control mode is read-only:
- AC energy measurement through approved enclosed meters or plug-in meters appropriate to the circuit.
- DC bus voltage and branch current measurement using suitably rated sensors.
- Rack temperature and fan status.
- Alarm logging and timestamped measurements.

Software control must not replace protective devices, emergency isolation or safe hardware interlocks. Remote switching of mains or high-energy DC loads is excluded from this baseline.

## 9. Design decisions

- **ADR-PH-001:** Hybrid AC/DC architecture; building AC distribution and internal DC distribution remain separate domains.
- **ADR-PH-002:** 24 V is the candidate primary low-voltage rail; actual supply rating is deferred until the DC load schedule is verified.
- **ADR-PH-003:** No arbitrary parallel connection of supplies.
- **ADR-PH-004:** Monitoring is read-only in the initial release.
- **ADR-PH-005:** Mains-side design and commissioning require qualified professional ownership.