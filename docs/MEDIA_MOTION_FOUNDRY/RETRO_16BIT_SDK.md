# Retro 16-bit Console Build Pipeline — Sega Mega Drive / Genesis

**ID:** EKTA-RETRO-16BIT-0001  
**Version:** 0.1.0  
**Status:** RESEARCHED — toolchain not installed, ROM not built, emulator tests NOT RUN  
**Parent:** EKTA Media & Motion Foundry

## 1. Target definition

Initial retro target: Sega Mega Drive / Genesis (Motorola 68000 main CPU, Z80 audio subsystem, VDP-based graphics, cartridge ROM). The target is not a generic modern game runtime. It has strict hardware, memory, video, audio and input constraints. The retro adapter must preserve a separate native build and validation path.

## 2. Toolchain candidates

| Component | Role | Current assessment |
|---|---|---|
| SGDK | C development kit, resource compiler, library and ROM build | primary candidate |
| m68k-elf GCC / binutils | 68000 cross-compilation and linking | SGDK toolchain dependency; exact versions must be pinned |
| Java runtime | SGDK resource tools dependency | required by upstream SGDK documentation |
| Make | reproducible build orchestration | candidate |
| BlastEm | Mega Drive emulator/debugging candidate | evaluate before integration |
| Genesis Plus GX | emulator core candidate | evaluate license, frontend and automation surface |
| MegaDev | lower-level Mega Drive / Mega CD development alternative | specialist candidate; not default |
| Gens / other emulator frontends | optional interactive QA | compatibility and maintenance review required |

SGDK upstream README identifies version 2.11 (April 2025), C development, m68k-elf GCC, Java for custom tools, rescomp resource compilation and ROM image generation. SGDK library/custom tools are described as MIT-licensed; compiler components and runtime exception terms must be reviewed independently. Pin an exact release and verify the checked-out license files before use.

## 3. Pipeline

source/assets → rights_and_format_check → resource_conversion → C/ASM_compile → link → ROM → emulator_smoke → frame/input/audio_review → checksum_and_evidence

1. **Project intake:** preserve source artwork, audio and level data as immutable Media Foundry assets.
2. **Asset conversion:** convert sprites, tiles, palettes, maps, fonts and audio into SGDK-supported resource declarations and compiled resources. Preserve conversion settings and source hashes.
3. **Hardware validation:** check palette, tile/map, sprite, VRAM, ROM/RAM, audio and frame-budget constraints against authoritative hardware references and the pinned SDK.
4. **Compile:** build C and optional 68000 assembly using pinned cross-compiler, linker script, SGDK library and rescomp.
5. **Package:** produce ROM plus map/symbol files, build log, source revision, SDK/compiler versions and SHA-256.
6. **Emulator test:** boot, region/TV mode, controller input, scene transitions, audio, reset and sustained frame pacing.
7. **Hardware test:** mark separately from emulator tests; require a physical console and appropriate legally obtained test hardware.
8. **Release:** distribute only original code/assets or content with verified rights. Never include copyrighted commercial ROMs, BIOS files or proprietary SDK components.

## 4. Native implementation constraints

The 16-bit pipeline must account for:
- 68000 CPU architecture and target ABI;
- VDP tile/sprite/plane/palette model and DMA timing;
- VBlank-driven updates and bounded per-frame work;
- fixed-point arithmetic where appropriate;
- constrained RAM/VRAM and ROM budget;
- controller polling and input debouncing;
- Z80/audio driver integration and audio resource formats;
- region and display timing differences.

Exact hardware limits must be sourced from reliable technical documentation and represented as versioned target profiles, not guessed constants in a generic engine.

## 5. Project layout

~~~text
retro-megadrive/
  game.project.json
  sgdk/
    src/
    inc/
    res/
    makefile
  assets/
    source-manifest.json
  build/
    rom/
    map/
    symbols/
    logs/
  evidence/
    toolchain.json
    build-report.json
    emulator-report.json
~~~

Generated binaries belong in local build outputs or release artifacts according to repository policy; do not commit generated ROMs by default.

## 6. Required adapter interface

- doctor: detect SGDK root, compiler, Java, Make and emulator; no network access.
- validate: inspect project structure and required tools/assets.
- build: invoke a pinned Makefile/toolchain with a controlled environment and timeout.
- test-emulator: run an explicitly configured emulator with a bounded test ROM and capture logs/screenshots where supported.
- report: emit tool versions, source commit, artifact hashes, exit status and test coverage.
- clean: only remove generated files under the project's declared build directory; never delete source assets.

No automatic SDK download or ROM upload. Provisioning is a separate, user-approved operation.

## 7. Acceptance matrix

| Test | Required evidence | State |
|---|---|---|
| Toolchain discovery | exact executable paths and versions | NOT RUN |
| Resource compilation | resource compiler log and exit code | NOT RUN |
| C/ASM compile and link | compiler/linker logs and exit code | NOT RUN |
| ROM integrity | file size, SHA-256, build manifest | NOT RUN |
| Emulator boot | emulator version, ROM hash, boot result | NOT RUN |
| Input | controller test trace | NOT RUN |
| Audio | audible test fixture and review | NOT RUN |
| Frame pacing | frame-time/frame-count trace | NOT RUN |
| Real hardware | console model, test setup and evidence | NOT RUN |

## 8. Upstream references

- SGDK source and README: https://github.com/Stephane-D/SGDK
- SGDK API documentation: https://stephane-d.github.io/SGDK/
- SGDK wiki: https://github.com/Stephane-D/SGDK/wiki
- Mega Drive development references: https://github.com/And-0/awesome-megadrive
- Mega CD / low-level alternative: https://github.com/drojaazu/megadev
- Raster Scroll graphics guide: https://rasterscroll.com/mdgraphics/
- Mega Drive architecture: https://www.copetti.org/projects/consoles/mega-drive-genesis

Accessed 2026-12-20. SGDK version statement is based on its upstream README; all installed toolchain versions and test results remain unverified.
