# EPF-01A BOM — Recycled-First

**Status:** PROPOSED; quantities are planning estimates, not procurement approval.

| Item | Qty | Function | Reuse note |
|---|---:|---|---|
| Bare RP2040 QFN-56 core PCB | 1 | Main controller/USB | Custom PCB; machine assembly recommended |
| ATmega8A DIP-28 or verified AVR board | 1 | Auxiliary controller | Confirm package, condition and clock |
| DIP socket / headers | 1 set | Replaceable connections | Inspect contacts |
| Breadboard or perfboard | 1 | Fixture | Breadboard for bring-up; perfboard later |
| 1 kΩ resistors | 3–6 | LED/test series resistance | Measure value |
| 10 kΩ resistors | 4–8 | Pull-up/reset/divider network | Measure value |
| 100 kΩ resistors | 2–4 | High-impedance divider options | Use only after calculation |
| LEDs | 3 | Indicators | Known low-current devices |
| Pushbuttons | 2 | Digital input fixture | Inspect |
| 10 kΩ potentiometer | 1 | ADC test source | Verify wiper |
| 100 nF capacitors | 2–4 | Local decoupling | Place near supply pins |
| Data-capable USB cable | 1 | Host link | Not charge-only |
| DMM | 1 | Continuity and safe measurement | Verify instrument range |
| Current-limited 3.3 V supply | 1 | AVR/fixture power | Use after power review |

## Optional phase-2 modules
ADS1115 ADC; 74HC4051 mux; 74HC165 input expansion; 74HC595 output expansion; I2C EEPROM; logic analyzer; level translator; rated USB-C CC/PD module.

These parts are not interchangeable protection devices. ADS1115 input range, mux voltage limits, logic thresholds, and translator direction/speed must be checked against exact datasheets.

## Do not buy yet
Do not order custom PCB, USB 3.x controller, PD controller, FPGA or expensive instrument until donor inventory, EPF-01A bring-up and interface requirements are reviewed.

## Cost policy
Track items as OWNED, RECOVERED, NEED, UNVERIFIED or REJECTED. Recovered parts still require identity, condition and rating evidence via EKTA EID.

A manufacturing BOM must add manufacturer part number or verified donor identity, footprint, ratings, reference designator, source, lifecycle status and approved substitute.


## Bare-chip core BOM
See [CORE_BOM.csv](CORE_BOM.csv) for the preliminary U1/U2/U3, USB-C, crystal, passives, protection, connectors and test-point schedule. It is not a purchase-ready AVL; exact MPNs and ratings must be frozen before procurement.
