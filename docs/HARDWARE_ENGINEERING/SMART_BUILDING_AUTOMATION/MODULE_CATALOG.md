# SBHAE — Functional Module Catalog

**Status:** PROPOSED | **Revision:** 0.1.0 | **Date:** 2026-12-11

This catalog describes module classes and interfaces. It is not a bill of materials, verified product inventory or claim that all modules belong in one installation.

## 1. Sensing and measurement

| Module family | Typical measurements / signals | Engineering notes |
|---|---|---|
| Temperature | Air, surface, pipe, ambient | Range, accuracy, response time and placement |
| Humidity | Relative humidity, dew-point inputs | Condensation and sensor drift |
| Pressure | Barometric, duct, water and differential | Range and wetted-material compatibility |
| Illuminance / color | Lux, CCT, spectral/color channels | Calibration and optical placement |
| Occupancy | PIR, mmWave, ultrasonic, door-state fusion | Presence is not identity |
| Contact / position | Reed, Hall, limit switch, encoder | Debounce, tamper and end-stop handling |
| Vibration / acoustic | Impact, machine vibration, sound level | Privacy and false-positive controls |
| Air quality | CO₂, VOC, PM1/PM2.5/PM10 | Sensor technology and calibration vary |
| Hazard detection | Smoke, CO, combustible gas, water leak | Use certified life-safety products; hobby sensors are not substitutes |
| Electrical metering | Voltage, current, power, energy, frequency, power factor | Isolation, CT polarity, accuracy class and installation rules |
| Water metering | Flow, pressure, tank level, leak | Wetted materials, pressure rating and fail-safe shutoff |
| Outdoor / environmental | Rain, wind, solar irradiance, UV, soil moisture | Exposure rating and installation location |

## 2. Actuation and output

- Relay and contactor interfaces, with coil drive and contact rating treated separately.
- Solid-state switching and semiconductor output stages, including thermal and leakage analysis.
- LED switching, dimming and tunable-white/RGB control.
- DC motor, stepper, servo and BLDC driver interfaces.
- Curtain, blind, shutter and damper actuators with limit and obstruction detection.
- HVAC fan, valve, thermostat and zone-control outputs.
- Pump and irrigation control with dry-run and pressure safeguards.
- Motorized water shutoff valves with position feedback and manual override.
- Door strike and smart-lock interfaces with independent egress and mechanical override.
- Infrared transmitters for legacy appliances; command transmission is not state confirmation.

## 3. Embedded compute and control

- Low-power MCU sensor node.
- MCU actuator node with hardware interlocks and watchdog.
- Multi-channel I/O controller.
- SBC / local automation host.
- PLC or dedicated building controller.
- Secure element / hardware identity module.
- Real-time clock and time synchronization interface.
- Isolated ADC, DAC, digital input and output expansion.
- Fieldbus transceiver and protocol bridge.
- Edge AI accelerator for bounded vision/audio/environmental inference.

## 4. Communication and gateway hardware

- Wi-Fi / Ethernet network interfaces.
- BLE commissioning and nearby-device communication.
- IEEE 802.15.4 radio modules for Thread or Zigbee, subject to stack and certification constraints.
- Sub-GHz radio for region-compliant devices and legacy interfaces.
- RS-485 transceivers for Modbus RTU and other supported serial field protocols.
- CAN transceivers where the device ecosystem requires CAN.
- KNX TP/IP interfaces and approved coupling components.
- DALI bus power/interface and DALI-2 control gear gateways.
- USB, UART, SPI and I²C expansion interfaces.
- PoE powered-device and power-sourcing equipment interfaces.

## 5. Functional building subsystems

### Lighting
Switching, dimming, scenes, occupancy/daylight response, color temperature, emergency-lighting interface and circuit-level energy measurement.

### Climate and ventilation
Room/zone temperature, humidity and CO₂; thermostat, fan-coil, boiler/heat-pump interface, dampers, ventilation, heat recovery and setpoint scheduling. Equipment safety and manufacturer interlocks remain authoritative.

### Shading and openings
Curtains, blinds, shutters, skylights, windows, rain/wind/sun sensors, obstruction detection and manual override.

### Water
Leak detection, flow and pressure monitoring, tank-level sensing, pump control, irrigation, filtration monitoring and motorized shutoff. A shutoff command requires position or flow confirmation.

### Energy
Submetering, circuit monitoring, load prioritization, PV inverter, battery storage, EV charging and demand response. Grid protection and inverter controls remain under certified equipment authority.

### Security and access
Door/window contacts, intrusion sensors, video intercom, access credentials, lock actuators, alarm panel integration and event logging. Privacy, egress and emergency access are mandatory constraints.

### Appliances and media
Smart plugs, appliance telemetry, infrared control, AV distribution and presence-aware scenes. High-power loads require rated switching hardware and installation review.

## 6. User interface and operations

- Wall-mounted keypad, touch panel, e-paper and status display.
- Mobile and web dashboards with role-based access.
- Local voice interface with explicit microphone privacy state.
- Installer commissioning interface, device discovery and diagnostics.
- Configuration backup/restore, firmware lifecycle and device replacement workflow.
- Event history, audit trail, notification routing and maintenance alerts.

## 7. Cross-cutting module requirements

Each module must define purpose, electrical and mechanical interface, power budget, environment, protocol, data model, command model, timing, failure modes, safe state, security identity, update process, test method, calibration needs, source provenance, lifecycle and replacement strategy.

## 8. Exclusions

A generic MCU, relay board, PIR module, MQ-series gas sensor or hobby camera must not be treated as a certified alarm, fire-protection, gas-safety, medical or security product. Selection must be based on exact part number, datasheet, certification, installation conditions and applicable jurisdiction.
