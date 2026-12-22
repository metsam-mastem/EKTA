# HES Embedded Workbench

**Status:** IMPLEMENTED — catalog, read-only API and behavioral GPIO demonstration  
**Parent:** Hardware & Embedded Systems Engineering (HES)  
**Entry point:** `/embedded`

## Purpose

The Embedded Workbench is the microcontroller-focused laboratory within HES. It starts with ESP32 and AVR/ATmega reference profiles, a 20-experiment learning catalog, a pin inspector and a deliberately bounded behavioral GPIO demonstration. It is not a clone of NavSprout and does not claim a full electrical simulator, C++ compiler, firmware flasher or physical-device bridge.

## Implemented in this slice

- JSON-schema-validated reference board profiles for ESP32-WROOM-32 DevKit and ATmega8A DIP-28.
- Twenty structured embedded experiments with objective, difficulty, components, concepts, code excerpt, maturity and safety notes. The current lab set targets the ESP32 reference profile; the ATmega8A profile is catalogued for pinout study, not silently treated as code-compatible.
- Read-only API for overview, boards, board detail, experiments and experiment detail.
- Behavioral GPIO output demonstration with board/pin validation and explicit non-physical result metadata.
- Browser workbench with board selection, pin filtering, experiment browsing and GPIO output demo.
- Tests for catalog integrity, API contracts, input-only pin rejection and page delivery.

## API

| Method | Route | Purpose |
|---|---|---|
| GET | `/api/v1/hes/embedded/overview` | Maturity and capability summary |
| GET | `/api/v1/hes/embedded/boards` | Reference board profiles |
| GET | `/api/v1/hes/embedded/boards/{board_id}` | One board and pinout |
| GET | `/api/v1/hes/embedded/experiments` | Lab catalog; optional `category` filter |
| GET | `/api/v1/hes/embedded/experiments/{experiment_id}` | Experiment detail |
| POST | `/api/v1/hes/embedded/simulate/gpio` | Bounded behavioral GPIO output |

Example request:

```json
{"board_id":"esp32-devkit-v1-wroom32","pin":"GPIO2","value":1}
```

The response labels itself `BEHAVIORAL_DEMO`, sets `physical_hardware_accessed=false`, and states the unmodeled electrical effects. It must not be represented as a physical measurement.

## Safety and fidelity boundary

- ESP32 GPIO is 3.3V logic and is not 5V tolerant.
- GPIO34–GPIO39 on the classic ESP32 profile are input-only.
- GPIO6–GPIO11 are normally connected to module flash.
- Strapping pins and UART pins require board- and boot-aware review.
- Motor, relay, servo and other inductive/high-current loads require appropriate drivers and separate power design.
- ATmega8A mapping is DIP-28 only; package and fuse configuration matter.
- Reference profiles are educational starting points, not substitutes for the exact board schematic, silicon datasheet or measured verification.

## Explicitly not implemented

- C/C++ compilation, ESP-IDF or Arduino CLI build.
- Firmware upload/flash, USB/serial access or device discovery.
- Electrical SPICE simulation, mixed-signal simulation or RF simulation.
- Full 3D board model, schematic capture, PCB editor or logic analyzer.
- Real ADC/PWM timing, Wi-Fi/BLE radio execution, FreeRTOS execution or motor dynamics.
- Authenticated hardware control, GPIO actuation, power control or unattended device access.

## Next engineering gates

1. Add exact board revisions and manufacturer schematic references; do not generalize clone pinouts.
2. Add read-only Arduino CLI / ESP-IDF toolchain discovery and reproducible build manifests.
3. Add build-only firmware pipeline before any flash capability.
4. Integrate external simulators through replaceable, permission-restricted adapters.
5. Add circuit graph and netlist contracts; reuse EID for component identity.
6. Add sampled-signal fixtures, analysis and measurement provenance.
7. Add explicit approval, audit, isolation and safety case before physical I/O.

## Canonical boundaries

- EID remains authoritative for electronic component identity and evidence.
- Semiconductor Atlas remains authoritative for semiconductor/device knowledge.
- HES owns lifecycle and hardware-project context.
- EKTA taxonomy, stable identifiers, source/evidence and graph contracts remain canonical.
- Simulator/compiler/device tools remain independent engines behind adapters.


## Primary technical references

- Espressif, [ESP32-DevKitC-1 board documentation](https://documentation.espressif.com/projects/arduino-esp32/en/latest/boards/ESP32-DevKitC-1.html) — board-level pin exposure, strapping pins, flash-connected GPIOs and input-only pins.
- Espressif, [ESP32 GPIO & RTC GPIO reference](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/gpio.html) — GPIO capability and restrictions.
- Espressif, [ESP32 datasheet](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf) — silicon-level electrical and pin constraints.
- Microchip, [ATmega8A data sheet DS40001974B](https://www.microchip.com/content/dam/mchp/documents/MCU08/ProductDocuments/DataSheets/ATmega8A-Data-Sheet-DS40001974B.pdf) — PDIP/TQFP pin configurations and device limits.
- Espressif, [Arduino-ESP32 LEDC API](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/ledc.html) — current `ledcAttach` / `ledcWrite` API surface.

The ATmega8A pin numbers in the DIP-28 profile follow the PDIP pin-configuration figure. Package-specific pin numbering must not be inferred from this profile.
