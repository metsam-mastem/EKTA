# CPL — Smart Art Lamp MVP Specification

**Product key:** CPL-SAL-001  
**Version:** 0.1.0  
**Status:** PROPOSED — bench prototype specification  
**Target:** One indoor, low-voltage decorative lamp with a removable electronics module

## 1. Problem hypothesis

Some buyers may value a decorative lamp that combines a handmade sculptural shell with controllable ambient light and repairable electronics. This is a hypothesis; buyer interviews and price tests are required.

## 2. MVP boundary

Included:
- handmade papier-mâché decorative outer shell;
- low-voltage LED module;
- external 5 V USB power input, subject to current and thermal design;
- physical on/off control;
- one simple brightness or color mode only if supported by the selected LED/control hardware;
- removable electronics tray or module;
- replaceable cable and LED assembly;
- care, power and operating instructions.

Excluded from first prototype:
- direct mains connection or exposed mains wiring;
- integrated lithium battery or charging circuit;
- water resistance or outdoor rating;
- voice assistant, cloud account or mandatory mobile app;
- unattended motion activation;
- high-power lighting, heating elements or sealed electronics;
- claims of fire resistance, structural strength or certified safety.

## 3. System decomposition

| Subsystem | Function | Design constraint |
|---|---|---|
| Craft shell | Form, appearance and light diffusion | Must remain separated from hot components and wiring stress |
| LED assembly | Light output | Select by measured current, temperature and optical suitability |
| Power interface | External 5 V input | Rated connector, strain relief and polarity protection |
| Control module | On/off and optional dimming | Default safe/off state; accessible service connection |
| Mechanical carrier | Holds electronics | Removable without damaging shell |
| Firmware (optional) | Mode and brightness control | No network dependency in MVP |
| Finish | Surface appearance and protection | Coating compatibility, curing and emissions review |

## 4. Preliminary design choices

- Prefer a certified external USB power adapter rather than designing a mains supply.
- Keep the electronics module removable and inspectable.
- Use low-temperature LED components and validate temperature at the hottest accessible shell location.
- Keep paper-based material away from heat sources; do not rely on an unverified coating as a fire barrier.
- Avoid placing the product near water, curtains, heaters or other ignition sources.
- Provide cable strain relief and prevent sharp edges from contacting insulation.
- Select an enclosure/liner material only after checking heat, adhesion, smoke and compatibility properties.
- Treat touch control, wireless control and battery power as later revisions requiring additional risk review.

These are design constraints, not evidence that the product is safe or compliant.

## 5. Required engineering records

- Product requirements and revision.
- Dimensioned shell and module drawings.
- BOM with manufacturer part number, source, quantity, unit cost and substitute status.
- Wiring diagram and connector pinout.
- LED current and power calculation.
- Thermal test method and results.
- Mechanical stability and cable-pull test.
- Electrical polarity, short-circuit and abnormal-condition test plan.
- Assembly, inspection and repair instructions.
- User care, placement and power instructions.

## 6. Prototype acceptance tests

| Test ID | Test | Acceptance criterion | Evidence |
|---|---|---|---|
| SAL-T01 | Visual inspection | No exposed sharp edges, loose debris or visible adhesive failure | Dated inspection photos |
| SAL-T02 | Power input | Correct polarity and stable operation at specified 5 V supply | Meter readings and test log |
| SAL-T03 | Current draw | Measured current remains within ratings of supply, cable, connector and LED module | Instrument ID and readings |
| SAL-T04 | Thermal behavior | Temperatures remain below the lowest applicable component/material limit with margin, under worst intended use | Time-series measurements |
| SAL-T05 | Mechanical stability | Unit remains stable on the specified level surface | Test setup and result |
| SAL-T06 | Cable strain relief | Normal handling does not transfer damaging force to solder joints or shell | Test record |
| SAL-T07 | Serviceability | Electronics can be removed and reinstalled without destroying the shell | Timed service record |
| SAL-T08 | Repeated operation | Defined on/off cycle test completes without functional or material degradation | Cycle count and observations |
| SAL-T09 | User instructions | Power rating, indoor use, placement and care limits are clear | Document review |

All tests are NOT RUN until performed and recorded. A pass on these prototype tests does not establish regulatory conformity or product certification.

## 7. Product variants after MVP

Only after the first version passes its gates:
- passive warm-white version;
- dimmable version;
- color-effect version;
- custom shell dimensions and surface finishes;
- replacement electronics module;
- commissioned editions for retail, hospitality or events.

Each variant requires its own BOM, acceptance criteria and cost calculation.
