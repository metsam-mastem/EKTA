# UEIL Hardware Platform Reference

## Strategy

Use modular nodes rather than one oversized workstation. Separate compute, storage, device I/O and hazardous machinery so each can be upgraded, isolated and powered down independently. Reuse existing equipment first; purchase only against a validated workload and compatibility matrix.

## Node classes

| Node | Function | Typical configuration |
|---|---|---|
| Control node | Local API, project context, orchestration and UI | Low-power x86_64/ARM; 8–16 GB RAM is a planning target for small deployments |
| Engineering workstation | CAD, EDA, development and visualization | Multi-core CPU, workload-appropriate RAM, NVMe, optional GPU |
| AI/GPU node | Local inference, vision and accelerated compute | Supported accelerator, adequate VRAM, cooling and PSU |
| Storage node | Project and artifact storage | NAS/SFF server, snapshots and independent backup |
| Edge node | Sensor aggregation and bounded protocol handling | SBC/MCU, isolated I/O, watchdog and local safe-state logic |
| Instrument interface | Measurement acquisition | Verified USB/Ethernet/serial interface and calibrated instrument |
| Fabrication controller | Job preparation and machine interface | Supported controller; independent safety chain |
| Network node | Segmentation and private connectivity | Router/firewall, managed switch, Wi-Fi AP and optional VPN gateway |

Memory figures are planning examples, not universal compatibility guarantees. Exact requirements depend on software versions, model sizes, dataset scale and concurrency.

## Compute

CPU architecture and core count are workload-specific. GPU selection depends on framework, driver, runtime, precision and VRAM compatibility. NVIDIA/CUDA is an optional accelerator path, not a mandatory platform dependency. Vendor-neutral CPU, Vulkan/OpenCL/WebGPU or other accelerators may have different feature coverage and performance. System RAM and VRAM are separate budgets. Monitor sustained load, throttling, PSU headroom and cooling.

Containers package applications; stronger OS/VM isolation may be needed for untrusted code or device privileges.

## Storage tiers

1. Fast workspace: NVMe for source, builds and active datasets.
2. Project store: versioned Git and artifact storage.
3. Bulk store: simulation, imaging, video and measurement datasets.
4. Backup: independent medium/location and protected snapshots.
5. Cache: disposable model, package and search caches.

Define retention, checksum, encryption, capacity alerts and restore testing. RAID is not backup.

## Instrumentation

Potential classes: DMM, oscilloscope, function generator, bench supply, electronic load, logic analyzer, frequency counter, LCR meter, thermal camera and environmental sensors. Each exact model requires verified protocol, electrical limits, calibration, driver and supported command subset.

Output enable, voltage/current range, relay state and load switching are separately gated operations. USB connectivity does not make remote configuration inherently safe.

## Fabrication

Additive: FDM/resin printer, slicer, material profile, enclosure and ventilation. Subtractive: CNC, workholding, tool library, spindle and emergency stop. Laser: wavelength/power-specific enclosure, interlocks, extraction and fire controls. Manual: soldering, rework, metrology, ESD and hand tools. Materials require traceability, storage, hazard and waste/reuse procedures.

Machine procurement requires safety, maintenance, consumables, noise, ventilation, calibration and total-cost assessment.

## Compatibility record

Capture manufacturer/model, revision, CPU/ISA, RAM, GPU/VRAM, storage, firmware/BIOS, OS/kernel, driver versions, power, cooling, network interfaces, USB topology, supported devices, constraints and evidence source. A hardware family name alone is insufficient compatibility evidence.
