# Raspberry Pi — Initial Hardware and Software Ecosystem Dossier

**Status:** RESEARCHED (official documentation review, limited scope)  
**Date:** 2026-12-09  
**Target:** Raspberry Pi computers, Raspberry Pi OS, Linux, GPIO and board documentation

## 1. Evidence-backed overview

Raspberry Pi is not one single board/software target. The official documentation covers multiple computer generations, Zero models, Compute Modules, processors, I/O controllers, Raspberry Pi OS, imaging, configuration, kernel work, remote access, security and related software.

The HES integration must therefore be model- and OS-aware. A capability record for a Raspberry Pi 4 must not be silently reused for a Raspberry Pi 5, Zero, Compute Module or Pico-class microcontroller.

The official hardware documentation describes GPIO and alternate functions such as SPI, I2C, UART, PWM and PCM. The pin voltage and mapping are board-specific; the cited pinout material identifies 3.3 V logic for the described header. Never assume Raspberry Pi GPIO is 5 V tolerant.

Raspberry Pi OS is a Linux-based platform with documented boot/configuration mechanisms, kernel and device-tree interfaces, remote access and image provisioning.

## 2. Architecture decomposition

- **Board/SoC layer:** board model, SoC, CPU/GPU, memory, storage, power, thermal and I/O controller.
- **Boot layer:** boot ROM/firmware/EEPROM and boot-mode behavior, depending on model.
- **OS layer:** Raspberry Pi OS release, Debian base, kernel, packages, services and configuration.
- **Hardware-description layer:** device tree, overlays, firmware configuration and peripheral enablement.
- **I/O layer:** GPIO, I2C, SPI, UART, PWM, PCM, USB, camera/display and network interfaces.
- **Application/edge layer:** Python/C/C++/Rust programs, services, containers, telemetry and local inference.
- **Management layer:** imaging, provisioning, updates, remote access, backup and recovery.

## 3. Candidate EKTA integration

The first Raspberry Pi adapter should be a **read-only inventory and capability inspector**:
- identify model and revision from local system metadata;
- collect OS image/release, kernel and architecture;
- enumerate interfaces and enabled overlays;
- report GPIO/I2C/SPI/UART capability as model-specific metadata;
- inspect service and package state without changing it;
- record temperature/throttling/health telemetry only where supported and non-invasive.

Later capabilities:
- reproducible OS image provisioning;
- remote project deployment;
- service lifecycle management;
- controlled GPIO/device workflows;
- edge job scheduling and telemetry ingestion.

Every write or actuation operation must be separately permissioned and audited.

## 4. Model-specific capability contract

A device manifest should include:
- board family/model/revision and SoC.
- memory/storage and power/thermal characteristics.
- OS image ID, release, kernel and architecture.
- bootloader/EEPROM state where applicable.
- GPIO header revision and pin mapping.
- enabled device-tree overlays and interfaces.
- connected HATs/peripherals and their source/evidence.
- network/remote-management posture.
- software packages, services and project deployment revision.

Do not assume the same GPIO pin assignment, UART default, boot configuration or peripheral availability across models.

## 5. Safety and security

- GPIO logic is low-voltage logic; never connect 5 V signals directly to a 3.3 V-only GPIO input.
- Confirm pin function, direction, pull-up/down, current limits and electrical compatibility from model-specific official documentation.
- Do not energize motors, relays, batteries or power electronics directly from GPIO.
- SSH keys, passwords and Wi-Fi credentials must not be stored in repository files or agent context.
- Remote access must be opt-in, authenticated and network-restricted.
- OS provisioning and firmware/EEPROM changes require explicit approval and recovery planning.

## 6. Open questions / NOT RUN

- No target Raspberry Pi model selected.
- No Raspberry Pi OS release baseline pinned.
- No device or local OS image available for inspection.
- No GPIO operation, remote session, provisioning or kernel change tested.
- Exact boot chain and hardware capabilities remain model-specific and require further research.
- Power, thermal, storage endurance and secure-boot posture not benchmarked.

## 7. Primary sources

- Official Raspberry Pi documentation: https://www.raspberrypi.com/documentation/
- Computer hardware documentation: https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
- Configuration documentation: https://www.raspberrypi.com/documentation/computers/configuration.html
- Raspberry Pi OS and imaging documentation: https://www.raspberrypi.com/documentation/computers/getting-started.html

The source register records the reviewed claims and their scope.


## 8. Additional official-source findings — 2026-12-09

Raspberry Pi's official hardware documentation states that current classic SBCs, Zero models and keyboard computers generally expose a 40-pin GPIO header, while earlier production models used a 26-pin header. Pin functions and mappings vary by model and board family, so EKTA must not treat a generic 40-pin layout as a universal hardware contract.

Critical electrical safety facts from the official documentation:
- GPIO logic is 3.3 V and is **not 5 V tolerant**. Applying 5 V directly to a GPIO pin can permanently damage the SoC.
- The documentation gives an individual GPIO output current limit of up to 16 mA and a combined GPIO current limit of 50 mA.
- Motors must not be driven directly from GPIO; use an appropriate motor driver. LEDs require current-limiting resistors.
- GPIO alternate functions include SPI, I2C, UART, PWM and PCM, but availability/mapping is pin- and model-dependent.

**Integration consequence:** Device Manager needs a board-model-specific capability profile, pin-map revision, electrical limits and safe interface contract. Read-only inventory is the first adapter milestone. Any GPIO output, power switching or actuator control requires explicit target confirmation, hardware interlock and per-operation authorization.

Primary-source additions:
- Official Raspberry Pi computer hardware and GPIO documentation: https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
- Official documentation source repository (GPIO reference): https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/computers/raspberry-pi/gpio-on-raspberry-pi.adoc
- Official documentation overview and model-specific hardware links: https://www.raspberrypi.com/documentation/
