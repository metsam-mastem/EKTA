# HES — Primary Source Register

**Status:** Initial source register; scoped public-documentation review  
**Captured:** 2026-12-09  
**Rule:** A source supports only the claims explicitly recorded below. Inclusion is not blanket endorsement or license approval.

| ID | Ecosystem | Source | Claims supported in this research pass | Limitations |
|---|---|---|---|---|
| HES-SRC-001 | Altium | https://www.altium.com/documentation/altium-developer-center/altium-designer/sdk | Official SDK is .NET; extensions are C# class libraries; schematic/PCB/library/application extension surface | Version/edition and entitlements still need confirmation |
| HES-SRC-002 | Altium | https://docs.developer.altium.com/ad-sdk-docs/ | SDK reference organization, extension hosting and documented object model | Reference may include undocumented members; not every API is guaranteed stable |
| HES-SRC-003 | Altium | https://docs.developer.altium.com/ad-sdk-docs/reference/ | SCH, PCB, DXP, EDP, ComponentLib and Embedded namespace families | Counts and members may change by SDK release |
| HES-SRC-004 | Altium | https://www.altium.com/documentation/altium-designer/scripting | Script projects, editor/debugger, DelphiScript default and legacy language support | Script API evolves; old examples may fail |
| HES-SRC-005 | Altium | https://developer.altium.com/ | Developer surfaces include Altium 365 API, Altium Designer SDK and Octopart API | API access and program enrollment may be required |
| HES-SRC-006 | Proteus | https://www.labcenter.com/documentation-contents/ | Official documentation covers schematic capture, VSM, instruments, analysis, scripts, SPICE models and ARES | Topic index only; detailed behavior requires manual sections |
| HES-SRC-007 | Proteus | https://www.labcenter.com/documentation/mergedProjects/VSM%20Simulation%20Manual/INTRODUCTION/About_VSM.htm | VSM mixed-mode SPICE3F5 simulator, animated models, interactive MCU/peripheral simulation and firmware workflows | Vendor description; model fidelity is not independently benchmarked |
| HES-SRC-008 | Proteus | https://www.labcenter.com/documentation/mergedProjects/VSM%20Simulation%20Manual/INTRODUCTION/About_the_Documentation.htm | Interactive vs graph-based simulation, instruments, microprocessor debugging, EasyHDL, SPICE models and advanced simulation topics | Some features require Advanced Simulation Features module |
| HES-SRC-009 | Proteus | https://www.labcenter.com/documentation/mergedProjects/VSM%20Studio/Content/Introduction.htm | VSM Studio compiler configuration and synchronized schematic/firmware debug | Exact compiler and processor support must be checked per version |
| HES-SRC-010 | Proteus | https://www.labcenter.com/documentation/mergedProjects/Schematic%20Capture%20Manual/OBJECT_SPECIFICS/Scripts.htm | Script blocks and SPICE/SPICEAGE script usage | Not evidence of a general-purpose automation API |
| HES-SRC-011 | Arduino | https://docs.arduino.cc/arduino-cli/ | CLI includes board/library management, sketch builder, board detection and uploader; used by official Arduino software | Version and platform-specific behavior require pinning |
| HES-SRC-012 | Arduino | https://docs.arduino.cc/arduino-cli/getting-started/ | CLI command organization, core install/list/update and JSON/log flags | Does not establish reproducible behavior for every third-party core |
| HES-SRC-013 | Arduino | https://docs.arduino.cc/arduino-cli/commands-reference/arduino-cli_compile | Compile command, build options, artifacts and optional upload flag | Must pin compiler/core/toolchain and environment |
| HES-SRC-014 | Arduino | https://docs.arduino.cc/arduino-cli/commands-reference/arduino-cli_upload | Separate upload command and explicit board/port arguments | Physical upload not tested |
| HES-SRC-015 | Raspberry Pi | https://www.raspberrypi.com/documentation/ | Official docs cover computers, OS, imaging, configuration, kernel, hardware, security and software | Broad index; model-specific pages must be consulted |
| HES-SRC-016 | Raspberry Pi | https://www.raspberrypi.com/documentation/computers/raspberry-pi.html | GPIO header functions and SPI/I2C/UART/PWM/PCM alternate functions for documented model | Do not generalize pinout/voltage to all board models |
| HES-SRC-017 | Raspberry Pi | https://www.raspberrypi.com/documentation/computers/configuration.html | Model-dependent UART and configuration behavior, including Raspberry Pi 5 differences | Must be checked against exact board/OS release |

## Research metadata

- Source access date: 2026-12-09.
- Primary-source preference: official vendor documentation and official API references.
- No product binaries were installed or executed in this session.
- No source code or proprietary internal implementation was accessed.
- No license/redistribution review was completed.
- Community tooling is not promoted to a verified dependency in this register.


| HES-SRC-018 | Altium | https://www.altium.com/documentation/altium-developer-center/quick-starts/ad-sdk?version=5.0 | SDK quick-start states Closed Beta and selected early-access availability; enrollment and licensed Altium Designer host required | Availability may change; verify access before adapter commitment |
| HES-SRC-019 | Altium | https://developer.altium.com/ | Altium 365 GraphQL is a separate server-side API for workspace data, events, entities, users and permissions; SDK is client-side extension surface | Access, authentication and entitlements require separate verification |
| HES-SRC-020 | Proteus | https://www.labcenter.com/documentation/mergedProjects/VSM%20Studio/Content/Compilers.htm | Official compiler matrix includes Arduino CLI (Proteus), and selected MicroPython/Python toolchains; firmware outputs are attached to simulation workflows | Supported MCU/compiler matrix is version-dependent |
| HES-SRC-021 | Proteus | https://www.labcenter.com/documentation/mergedProjects/VSM%20Studio/Content/Testing_and_Debugging.htm | VSM Studio debugging facilities and Cortex-M GDB Remote Serial Protocol server documentation | Debug interface is not a general automation API |
| HES-SRC-022 | Proteus | https://www.labcenter.com/simulation/ | Product overview describes co-simulation of supported firmware with mixed-mode circuit simulation and peripherals | Vendor claims; validate target device/model coverage |
| HES-SRC-023 | Arduino | https://docs.arduino.cc/arduino-cli/getting-started | Current getting-started page identifies Arduino CLI v1.6.0 | Other current command pages show v1.5.1; pin actual installed version |
| HES-SRC-024 | Arduino | https://docs.arduino.cc/arduino-cli/commands-reference/arduino-cli_compile | Compile is a distinct command that creates build outputs | Exact build reproducibility needs core/compiler/dependency lock |
| HES-SRC-025 | Arduino | https://docs.arduino.cc/arduino-cli/commands-reference/arduino-cli_upload | Upload is separate and does not compile before uploading | Device/port access and flashing require explicit authorization |
| HES-SRC-026 | Raspberry Pi | https://www.raspberrypi.com/documentation/computers/raspberry-pi.html | Current documented GPIO: 3.3 V logic, not 5 V tolerant; published per-pin and aggregate current limits; SPI/I2C/UART/PWM/PCM functions | Limits and mappings must be verified for exact model/revision; do not generalize to Pico or Compute Module variants |

## Research metadata addendum

The additional review strengthens the source base but does not change the execution status: no Altium SDK access, Proteus installation, Arduino CLI build, Raspberry Pi GPIO operation, firmware flashing or physical measurement was performed.


| HES-SRC-027 | Espressif | https://documentation.espressif.com/projects/arduino-esp32/en/latest/boards/ESP32-DevKitC-1.html | ESP32 DevKitC board pin exposure, strapping-pin functions, flash-connected GPIO6–GPIO11 and input-only GPIO34–GPIO39 | Board-specific; do not assume all DevKit clones share this exact layout |
| HES-SRC-028 | Espressif | https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/gpio.html | Classic ESP32 GPIO matrix, pin functions, ADC assignments and restrictions | Chip-family and silicon-revision specific |
| HES-SRC-029 | Espressif | https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf | ESP32 silicon pin restrictions, electrical limits and input-only GPIO34–GPIO39 | Must be paired with exact module and board documentation |
| HES-SRC-030 | Microchip | https://www.microchip.com/content/dam/mchp/documents/MCU08/ProductDocuments/DataSheets/ATmega8A-Data-Sheet-DS40001974B.pdf | ATmega8A PDIP pinout, peripheral multiplexing and device electrical characteristics | DIP-28 pin mapping must not be applied to TQFP/VQFN packages |
| HES-SRC-031 | Espressif Arduino Core | https://docs.espressif.com/projects/arduino-esp32/en/latest/api/ledc.html | Arduino-ESP32 LEDC API including `ledcAttach` and `ledcWrite` | API version must be pinned; code snippets are references, not built firmware |

## Embedded Workbench source review

- Source access date: 2026-12-10.
- The ESP32 and ATmega8A reference records are linked to official vendor documentation.
- ATmega8A DIP-28 pin numbers were cross-checked against the PDIP pin-configuration figure in DS40001974B.
- No firmware was compiled, no board was flashed, and no physical electrical measurement was performed.

## PESA source register

Power-electronics-specific primary references and research limitations are tracked in [PESA source register](POWER_SUPPLY/09_SOURCE_REGISTER.md). The PESA register is scoped research evidence, not blanket license approval or proof of simulator/model fidelity.

