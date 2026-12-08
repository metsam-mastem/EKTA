# Intel Platform and Semiconductor Engineering Atlas

**Status:** DRAFT research baseline | **Date:** 2026-12-09

## System boundary

Intel spans CPU architecture and products, client/server platforms, GPU and accelerator software, FPGA/adaptive-compute history, foundry/manufacturing strategy and developer tools. Separate Intel-designed silicon, Intel-manufactured silicon, third-party fabrication and product branding.

## Technical map

- **CPU/ISA:** x86-64 architecture, microarchitecture families, instruction extensions, cache hierarchy, memory controllers, I/O and RAS. ISA compatibility is not microarchitectural equivalence.
- **Client/data center:** Core and Xeon families, platform chipsets, firmware, memory and PCIe/CXL connectivity; record exact SKU and generation.
- **GPU:** Intel Xe architecture families and integrated/discrete GPU products; architecture and supported features vary by generation.
- **FPGA/adaptive compute:** Intel's FPGA portfolio and its historical product lineage; track ownership/product transitions and current support separately.
- **Programming:** oneAPI, DPC++/SYCL, OpenMP offload, LLVM-based compiler toolchains and device-specific backends.
- **AI inference:** OpenVINO model conversion, graph optimization and inference deployment; document supported device plugins and operator coverage per release.
- **Operations:** drivers, firmware, power management, telemetry, profiling, debugging and platform validation.

## Architecture questions

1. What exact ISA extensions and microarchitecture apply to the selected SKU?
2. What are the core/cache/NUMA/memory-channel and PCIe/CXL topology details?
3. Which GPU architecture, execution units, matrix engines and memory model are supported?
4. Which SYCL features/backends and OpenMP offload targets are supported by the exact compiler version?
5. What OpenVINO device plugin, precision and operator coverage apply?
6. Which FPGA tools, boards, IP and lifecycle are supported?
7. How do firmware, drivers, OS and security advisories affect compatibility?

## Primary sources

- Intel architecture and software developer manuals: https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html
- oneAPI 2026 release notes: https://www.intel.com/content/www/us/en/developer/articles/release-notes/oneapi-toolkit/2026.html
- Intel SYCL introduction: https://www.intel.com/content/www/us/en/docs/sycl/introduction/latest/index.html
- OpenVINO documentation: https://docs.openvino.ai/
- Intel FPGA documentation: https://www.intel.com/content/www/us/en/products/details/fpga/development-tools.html

## Open gaps

Per-generation CPU/GPU architecture records, exact part-number matrices, compiler/backend compatibility, OpenVINO operator coverage, FPGA tool lineage and reproducible CPU/GPU/AI measurements remain open.
