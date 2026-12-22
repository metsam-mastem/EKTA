# Arduino — Initial Software Ecosystem Dossier

**Status:** RESEARCHED (official documentation review, limited scope)  
**Date:** 2026-12-09  
**Target:** Arduino CLI and the broader Arduino development ecosystem

## 1. Evidence-backed overview

Arduino CLI is officially described as an all-in-one command-line solution for board and library management, sketch building, board detection, uploading and related development tasks. Arduino states that the CLI is the core of official development software including Arduino IDE and Arduino Web Editor.

The official documentation exposes a machine-oriented command structure and also documents a gRPC interface. This makes Arduino CLI a strong first candidate for a deterministic EKTA adapter.

The documented ecosystem includes:
- CLI configuration and data directories.
- Board/package index and platform specification.
- Core installation and version management.
- Library specification and library management.
- Sketch project structure and build process.
- Board discovery and pluggable discovery.
- Pluggable serial monitor.
- Compile, upload, debug, monitor, profile and package operations.
- Machine-readable JSON output and gRPC integration.

## 2. Architecture decomposition

- **CLI command layer:** stable user-facing commands and machine-readable outputs.
- **Configuration layer:** config files, data directories and additional package index URLs.
- **Platform/package layer:** board package indexes, core definitions, tool dependencies and board options.
- **Library layer:** library metadata, version resolution and installation.
- **Sketch/build layer:** source layout, preprocessing, compiler/linker flags, build properties and generated artifacts.
- **Discovery/transport layer:** board and serial-port discovery, upload protocol and monitor.
- **Debug layer:** debugger and programmer integrations, dependent on target platform and installed tools.
- **Extension layer:** third-party cores, libraries and package indexes with their own provenance and supply-chain risk.

## 3. Adapter recommendation

Use Arduino CLI as the initial firmware adapter rather than automating the GUI.

Recommended staged capabilities:
1. `DISCOVER`: CLI version, configuration, installed cores/libraries and detected board/ports.
2. `RESOLVE`: identify FQBN, core version, library versions and toolchain dependencies.
3. `BUILD`: compile in a controlled workspace, capture JSON output/logs and hash artifacts.
4. `TEST`: run host-side or simulator tests where available.
5. `UPLOAD`: disabled by default; require explicit target/port confirmation and approval.
6. `MONITOR`: explicit serial-port permission and bounded session.

The CLI distinguishes compilation from upload. The compile command has an optional upload flag; a separate upload command also exists. HES should never enable upload implicitly as a side effect of build.

## 4. Reproducibility contract

A firmware build manifest should include:
- Arduino CLI version.
- FQBN and board options.
- Core/package index URL, version and package checksum.
- Library names, versions, source and license.
- Sketch source revision and build profile.
- Compiler/toolchain versions and build properties.
- Build command, environment and output hashes.
- Warnings and build result.

Do not automatically update all cores/libraries in a reproducible build. Pin versions and use an isolated configuration/data directory.

## 5. Security and supply-chain boundaries

- Third-party board package URLs and libraries are untrusted dependencies until reviewed.
- Never store Wi-Fi credentials, signing keys or device secrets in sketch source or build logs.
- Build in a restricted workspace; do not allow arbitrary package hooks without review.
- USB/serial access and flashing are separate permissions.
- Upload must identify the exact board, FQBN, port and expected firmware artifact before approval.

## 6. Open questions / NOT RUN

- Arduino CLI version baseline and host OS matrix not pinned.
- No CLI installed or invoked in this research session.
- No board/core/library package installed.
- No build fixture compiled.
- No physical board discovery, upload or serial monitor tested.
- No dependency lock/air-gap procedure validated.
- Exact behavior differs across third-party board packages and needs per-platform testing.

## 7. Primary sources

- Arduino CLI documentation: https://docs.arduino.cc/arduino-cli/
- CLI getting started: https://docs.arduino.cc/arduino-cli/getting-started/
- Command reference: https://docs.arduino.cc/arduino-cli/commands-reference/arduino-cli
- Core commands: https://docs.arduino.cc/arduino-cli/commands-reference/arduino-cli_core
- Compile command: https://docs.arduino.cc/arduino-cli/commands-reference/arduino-cli_compile
- Upload command: https://docs.arduino.cc/arduino-cli/commands-reference/arduino-cli_upload

The source register records the reviewed claims and their scope.


## 8. Additional official-source findings — 2026-12-09

Arduino's current CLI documentation describes Arduino CLI as the machine-facing foundation of Arduino IDE and Arduino Web Editor, providing board/library managers, sketch builder, board detection, uploader and gRPC interfaces. The docs also publish specifications for package indexes, platform packages, libraries, sketch layout, pluggable discovery/monitor and backward compatibility.

Important operational distinction: the CLI compile command compiles a sketch; the upload command uploads an already-built sketch and explicitly does not compile it first. EKTA should therefore model compile and upload as different jobs with different capability grants and evidence.

The official docs currently identify CLI v1.6.0 in the getting-started material and v1.5.1 in the command reference pages retrieved during this review. Pin the exact installed version and do not infer one global version from mixed documentation pages.

Primary-source additions:
- Arduino CLI overview and machine interface: https://docs.arduino.cc/arduino-cli/
- Getting started and CLI v1.6.0: https://docs.arduino.cc/arduino-cli/getting-started
- Compile command reference: https://docs.arduino.cc/arduino-cli/commands-reference/arduino-cli_compile
- Upload command reference: https://docs.arduino.cc/arduino-cli/commands-reference/arduino-cli_upload
- Package and platform specifications are linked from the CLI documentation.
