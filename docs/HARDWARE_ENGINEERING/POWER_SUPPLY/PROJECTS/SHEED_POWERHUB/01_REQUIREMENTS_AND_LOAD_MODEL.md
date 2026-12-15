# 01 — Requirements and Load Model

## 1. User requirements

| ID | Requirement | Initial interpretation | State |
|---|---|---|---|
| PH-REQ-001 | Serve three adjacent usage zones | Workshop, studio and bedroom | PROPOSED |
| PH-REQ-002 | Single-phase AC input | Nominal 230 V AC, 50 Hz; verify at site | ASSUMED |
| PH-REQ-003 | Modular rack installation | 19-inch rack, preliminary 18U / 800 mm depth | PROPOSED |
| PH-REQ-004 | Support mixed loads | PC, displays, audio, LED, electronics tools, soldering station, fans and chargers | INCOMPLETE INVENTORY |
| PH-REQ-005 | Provide low-voltage distribution | 24 V primary DC bus; 12 V and 5 V derived rails as required | PROPOSED |
| PH-REQ-006 | Allow future expansion | Spare rack units, labeled reserve capacity and replaceable modules | PROPOSED |
| PH-REQ-007 | Improve fault isolation | Individually protected DC branches; AC circuit separation only where supplied by separate building circuits | PROPOSED |
| PH-REQ-008 | Support monitoring | Energy, DC voltage/current and rack temperature monitoring | OPTIONAL |
| PH-REQ-009 | Safe operation | Professional AC design and commissioning; protected DC branches | MANDATORY |

## 2. Provisional AC load inventory

The following values reproduce an early planning estimate. They are placeholders, not measured consumption or nameplate evidence.

| Load | Quantity | Assumed input power each | Subtotal |
|---|---:|---:|---:|
| PC | 1 | 500 W | 500 W |
| Displays | 2 | 45 W | 90 W |
| Audio equipment | 1 group | 150 W | 150 W |
| LED lighting | 1 group | 120 W | 120 W |
| Electronic instruments | 1 group | 100 W | 100 W |
| Soldering station | 1 | 80 W | 80 W |
| Fans | 2 | 60 W | 120 W |
| Chargers | 1 group | 100 W | 100 W |
| **Total provisional connected load** |  |  | **1,260 W** |

At 230 V and unity power factor, the arithmetic current is 1,260 / 230 = 5.48 A. A 30% planning margin gives 1,638 W and 7.12 A at unity power factor. These values are not a circuit rating recommendation. Actual RMS current depends on power factor, efficiency, waveform, startup current and simultaneous operation. Resistive heaters, motor loads, switch-mode supplies and UPS input behavior differ.

**Correction to the early concept:** 1,260 W is the provisional total of the listed AC equipment. It does not imply that a 480 W / 24 V DC supply can power all listed equipment. The DC supply serves only loads explicitly selected for compatible low-voltage DC operation. PC, displays, soldering station and other mains-input devices remain AC loads unless their manufacturers provide an approved external DC input.

## 3. DC load inventory — required before supply sizing

No verified DC load schedule has yet been supplied. Complete one record per load:

| Field | Required data |
|---|---|
| Load ID | Stable branch identifier |
| Device / manufacturer / model | Exact identity |
| Nominal voltage | 24 V / 12 V / 5 V or other |
| Allowed voltage range | Manufacturer specification |
| Continuous current / power | Datasheet or measured value |
| Peak / startup current | Datasheet or measured waveform |
| Polarity and connector | Exact pinout and connector family |
| Cable length | One-way route length |
| Duty cycle | Continuous / intermittent |
| Noise sensitivity | Especially audio and measurement equipment |
| Required branch protection | To be calculated from load and wiring |
| Evidence | Datasheet URL, page, revision or measurement record |

Do not choose a DC power supply by selecting a familiar wattage first. Sum the validated DC load profile, account for simultaneous demand, transient/inrush behavior, ambient derating, conversion losses and reserve capacity, then select the supply and branch distribution.

## 4. First-order 24 V capacity reference

A 24 V / 20 A supply has a nominal output envelope of 480 W. At 80% planned utilization, the continuous design target would be 384 W before applying any additional thermal derating or transient constraints. This is a planning example, not a recommendation to purchase that model before the DC load inventory is complete.

For a 24 V branch, first-order current is P / V. Cable voltage drop for a two-conductor copper circuit can be estimated as:

    ΔV = 2 × ρ × L × I / A

where L is one-way length, I is branch current, A is conductor cross-section and ρ is copper resistivity at the assumed temperature. Final conductor selection must also account for installation method, insulation temperature, bundling, ambient temperature, connector limits, fault protection and applicable standards. Voltage-drop arithmetic alone does not establish safe cable ampacity.

## 5. UPS sizing inputs

UPS selection is blocked until the protected-load list and required runtime are defined. Required data:
- Real watts and VA for each protected load.
- Power factor and crest factor where relevant.
- Startup/inrush and overload behavior.
- Required runtime at beginning and end of battery life.
- Battery chemistry, replacement/service policy.
- UPS topology, output waveform and transfer behavior.
- Manufacturer-approved load and environmental limits.

A “1500 VA” label does not mean 1500 W output. Compare the UPS's separately stated watt rating and runtime curve against the measured load.

## 6. Site survey checklist

- Identify every supplying building circuit and upstream protective device.
- Record circuit labels, rated current, RCD/RCCB/RCBO type and rating, conductor details where accessible, and whether circuits are shared with other rooms.
- Have a qualified electrician verify PE continuity, polarity, fault protection and installation suitability.
- Record outlet locations, cable routes, rack ventilation, dust, humidity and ambient temperature.
- Measure real operating load using a suitable plug-in power meter or professional instrument; do not open energized distribution equipment.
- Record peak/startup behavior only with suitable instruments and safe procedures.

## 7. Requirements exit criteria

The load model is READY FOR DETAILED DESIGN only when the AC and DC inventories are independently complete, site circuits are identified, simultaneous-use cases are agreed, and a qualified professional has reviewed the proposed AC interface.