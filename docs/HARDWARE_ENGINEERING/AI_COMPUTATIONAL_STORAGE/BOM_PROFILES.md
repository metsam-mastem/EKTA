# AICS — Bill of Materials Profiles

**Status:** PROPOSED — categories only; no procurement approval  
**Currency:** Prices omitted until region, availability and exact part selection are verified.

## Profile A — CSP development prototype (recommended)

| Subsystem | Candidate class | Selection constraints | Notes |
|---|---|---|---|
| Host | Existing Linux PC/workstation | PCIe slot, IOMMU controls, Linux driver support | Reuse existing host |
| Storage | Commodity NVMe SSD | Health access, capacity, sustained workload behavior | Do not modify SSD firmware |
| Compute | FPGA/SoC PCIe development kit | PCIe interface, supported toolchain, accessible DMA, documentation | Select after workload baseline |
| Local memory | Board DDR/LPDDR | Capacity and bandwidth matched to kernel | Board-integrated preferred |
| Cooling | Vendor-rated heatsink/fan | Sustained thermal envelope | Measure, do not infer |
| Power | Host slot or approved auxiliary input | Board power budget and connector limits | Electrical review required |
| Debug | JTAG/UART as supported | Recovery and observability | Secure access |
| Software | Linux, host SDK, vendor/open toolchain | Version pinning and license review | No proprietary dependency assumed |

## Profile B — Custom PCIe accelerator card
Adds FPGA/SoC selected from measured kernel needs; PCIe edge connector and controlled-impedance routing; power conversion, sequencing, monitoring and protection; clocking, reset, JTAG and UART; local DDR; thermal solution validated at sustained load; and a board management controller only if justified.

This profile requires schematic review, SI/PI analysis, thermal design, DFM/DFT, manufacturing test and regulatory assessment before fabrication.

## Profile C — Integrated CSD
Adds a licensed/documented NVMe controller or approved reference platform; NAND package sourcing and controller/firmware integration rights; ECC, bad-block management, wear leveling, power-loss behavior and recovery design; compute subsystem, local memory and internal interconnect; NVMe interoperability, endurance and qualification program.

This profile is not a v0.1 build target. NAND controller and flash-management engineering are substantial independent workstreams.

## Selection scorecard
Confirm supported PCIe generation/lane width and host compatibility; DMA and IOMMU behavior; local memory capacity/bandwidth; toolchain availability, license and Linux support; sustained power and thermal limits; debug/recovery access; documentation and lifecycle availability; total cost and reuse potential.

No exact part is endorsed by this document.
