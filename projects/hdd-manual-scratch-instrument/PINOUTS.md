# HMSI Pinout and Wiring Reference

**Revision:** 0.1.1  
**Scope:** Manual position sensing only.  
**Status:** Reference pin mapping documented; exact donor HDD flex-circuit mapping is drive-specific and NOT IDENTIFIED.

## 1. Critical architecture distinction

The HDD actuator voice-coil motor (VCM) is **not electrically connected** in HMSI v0.1. The actuator arm is moved by hand and its position is measured by a separate potentiometer/fader. The VCM coil is not an audio input, not a sensor output, and not connected to Arduino pins.

## 2. Linear potentiometer / fader pinout

A standard three-terminal passive potentiometer used as a voltage divider:

| Pot terminal | Connection | Function |
|---|---|---|
| Outer terminal 1 | Arduino 5V (or 3.3V for 3.3V-only MCU) | Reference high |
| Center terminal | Arduino A0 | Wiper / measured position |
| Outer terminal 2 | Arduino GND | Reference low |

The two outer terminals can be swapped; this only reverses the direction of the measured value. The center terminal is the wiper.

### Wiring diagram (text)

```text
Arduino Nano                         10k linear potentiometer
-----------                         ------------------------
5V  -------------------------------- Outer pin 1
A0  -------------------------------- Center pin (WIPER)
GND -------------------------------- Outer pin 2

HDD actuator arm -- mechanical linkage -- fader shaft
VCM coil terminals: NOT CONNECTED / INSULATED
```

For a 3.3V-only MCU, power the potentiometer from 3.3V, not 5V. Never allow the A0 voltage to exceed the MCU ADC input limit. Confirm the exact board variant and pinout before wiring.

## 3. Arduino Nano (classic ATmega328P) relevant pins

| Board pin | HMSI use |
|---|---|
| 5V | Potentiometer reference high (classic 5V Nano only) |
| GND | Potentiometer reference low |
| A0 | Potentiometer wiper |
| USB | MCU power and serial data to host |
| D0/RX, D1/TX | Hardware serial; avoid external wiring while using USB serial unless required |

Use the official Arduino Nano pinout PDF: https://content.arduino.cc/assets/Pinout-NANO_latest.pdf

This table is for the classic 5V Arduino Nano / ATmega328P only. Nano Every, Nano 33, ESP32-based Nano variants and clones may have different voltage limits and pin mappings.

## 4. HDD actuator VCM terminals — identification only

There is no universal HDD actuator connector pinout. Flex-circuit pad count, routing, preamplifier connections and coil topology vary by drive model. Do not infer the VCM terminals from connector position or wire color.

If documenting the donor drive for a later, separately reviewed powered-actuator experiment:
1. Keep the HDD disconnected from all power.
2. Visually identify the copper VCM winding and its solder joints on the actuator flex.
3. Use a multimeter in resistance mode to find a low-resistance winding pair. Record all candidate pad-to-pad readings before making any connection.
4. Do not assume a reading or terminal pair from another HDD applies to this drive.
5. Do not inject a battery, USB power, audio signal or amplifier output into any flex pads.
6. For HMSI v0.1, leave all VCM pads untouched and insulated.

A community project reports 8–25 ohms for some HDD actuator coils, but this is not a universal specification and must not be used as a pin-identification rule. Reference: https://www.hackster.io/Gamma/hd4-motor-550433

## 5. Optional optical sensor revision

An optical mouse sensor is a possible non-contact alternative to a mechanical fader, but there is no universal pinout for salvaged mouse sensors. Sensor IC, lens, LED drive, supply voltage and interface (often proprietary or SPI-like) must be identified from the exact IC marking and datasheet. Do not connect an unidentified sensor module to the MCU based only on wire colors.

## 6. Reference diagrams

- HDD VCM anatomy: https://www.physicsforums.com/attachments/a-partially-disassembled-voice-coil-actuator-jpg.172831/
- Potentiometer-to-Arduino analog input: https://docs.arduino.cc/built-in-examples/basics/ReadAnalogVoltage
- Classic Arduino Nano official pinout: https://content.arduino.cc/assets/Pinout-NANO_latest.pdf

## 7. Pre-power checklist

- [ ] Exact MCU model/variant confirmed.
- [ ] Potentiometer outer terminals verified with multimeter.
- [ ] Wiper identified as center terminal.
- [ ] MCU ADC voltage limit confirmed.
- [ ] 5V/GND short check completed.
- [ ] VCM coil electrically isolated.
- [ ] No wire attached to unidentified HDD flex pads.

## 8. Evidence state

| Item | Status |
|---|---|
| Generic potentiometer pinout | RESEARCHED |
| Classic Nano pinout | RESEARCHED |
| Donor HDD VCM terminal mapping | NOT IDENTIFIED |
| Exact donor-drive pad mapping | BLOCKED pending model/photo/multimeter readings |
| Physical wiring verification | NOT RUN |
