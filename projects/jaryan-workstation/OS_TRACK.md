# Parallel OS Engineering Track

**Track ID:** JWSTN-OS-RD · **Status:** PARALLEL / RESEARCH-ONLY

## Objective
Evaluate a dedicated JARYAN operating environment for target hardware while preserving a safe, independent Android/Linux workstation delivery path.

## Workstreams
1. Hardware compatibility: SoC, boot chain, partition map, bootloader, firmware, device tree and kernel source.
2. Kernel/userspace: configuration, modules, init, root filesystem and service manager.
3. Drivers/firmware: display, touch, GPU, camera, audio, modem, Wi-Fi, Bluetooth, USB, sensors and power.
4. Build pipeline: reproducible toolchain, provenance, image assembly, checksums and validation.
5. Virtual validation: static image inspection, emulator/VM where supported, boot tests on non-primary hardware.
6. Recovery engineering: stock image provenance, recovery mode, backup validation and rollback procedure.

## Target device inventory
- Model: 2312DRA50G; codename: garnet.
- SoC reported: SM7435; ABI: arm64-v8a.
- Android 16 / SDK 36.
- Firmware fingerprint observed: Redmi/garnet_global/garnet:16/BP2A.250605.031.A3/OS3.0.304.0.WNRMIXM:user/release-keys.
- Bootloader observed locked; verified boot green.
- Kernel observed: 5.10.246-android12-9.

These are inventory observations, not proof of custom OS support. Device support, firmware prerequisites, kernel source and recovery procedures remain to be verified against authoritative sources.

## Hard safety gates
- No unlock, wipe, flash, partition write, boot image patch, root install or firmware downgrade in current phase.
- Read-only inventory and source research only.
- Do not infer Docker, KVM, namespaces or cgroups from kernel version alone.
- No image is bootable until tested in an isolated emulator or on dedicated non-primary hardware.
- Any later physical-device operation requires a separate written plan, verified matching images, verified backup, recovery media and explicit per-operation approval.

## Exit criteria
Compatibility dossier with exact source revisions, device tree, kernel build instructions, firmware dependencies, partition evidence, recovery path, hardware gaps and reproducible non-destructive image build. Until then device deployment is BLOCKED.
