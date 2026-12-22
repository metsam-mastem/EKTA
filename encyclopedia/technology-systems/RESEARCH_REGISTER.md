# Technology Systems Atlas — Research Register

**Access/review baseline: 2026-12-07**

This register prioritizes first-party technical documentation. A URL in this list is a research lead and provenance pointer, not a blanket endorsement of every claim on the page.

| ID | Organization / scope | Source | Evidence use | Review note |
|---|---|---|---|---|
| GTCSA-SRC-001 | NVIDIA Blackwell | https://docs.nvidia.com/cuda/blackwell-tuning-guide/ | CUDA tuning, Blackwell GPU programming and NVLink behavior | Vendor documentation; check guide revision and exact GPU generation |
| GTCSA-SRC-002 | NVIDIA architecture | https://resources.nvidia.com/en-us-blackwell-architecture | Blackwell system and NVLink overview | Vendor technical overview; distinguish system claims from measured results |
| GTCSA-SRC-003 | Intel Xe GPU | https://www.intel.com/content/www/us/en/docs/oneapi/optimization-guide-gpu/2025-2/intel-xe-gpu-architecture.html | Xe GPU execution blocks and architecture terminology | Generation-specific guide |
| GTCSA-SRC-004 | Intel oneAPI | https://www.intel.com/content/www/us/en/developer/articles/release-notes/oneapi-toolkit/2026.html | Toolkit support and release changes | Check 2026.2 release and supported hardware list |
| GTCSA-SRC-005 | Apple silicon | https://developer.apple.com/documentation/apple-silicon | Native arm64 software and platform optimization | Developer-facing abstraction; not a full microarchitecture disclosure |
| GTCSA-SRC-006 | Apple Hypervisor | https://developer.apple.com/documentation/Hypervisor | Hardware-assisted virtualization APIs | Platform/entitlement-specific |
| GTCSA-SRC-007 | Apple Virtualization | https://developer.apple.com/documentation/virtualization | VM management and VIRTIO device interfaces | OS and hardware support vary |
| GTCSA-SRC-008 | Google TPU architecture | https://docs.cloud.google.com/tpu/docs/system-architecture-tpu-vm | TPU VM, host and device architecture | Cloud service and generation-specific |
| GTCSA-SRC-009 | Google TPU | https://cloud.google.com/tpu | TPU matrix compute and workload positioning | Vendor overview; validate current product availability |
| GTCSA-SRC-010 | Google JAX AI stack | https://docs.cloud.google.com/tpu/docs/jax-ai-stack | JAX/XLA and ML lifecycle ecosystem | Software version and supported TPU generations matter |
| GTCSA-SRC-011 | Microsoft WSL | https://learn.microsoft.com/windows/wsl | Windows/Linux developer environment | Distinguish WSL 1 and WSL 2 behavior |
| GTCSA-SRC-012 | Microsoft WSL architecture | https://learn.microsoft.com/windows/wsl/opensource | WSL component decomposition | Open-source project implementation details may evolve |
| GTCSA-SRC-013 | Arm architecture | https://developer.arm.com/documentation | ISA, architecture and programming model | Use exact architecture revision/profile |
| GTCSA-SRC-014 | Arm Neoverse CSS N2 | https://developer.arm.com/Compute%20Subsystems/Neoverse%20N2%20Compute%20Subsystem | Compute subsystem example and platform IP | Product-specific configuration; some performance values are estimates |
| GTCSA-SRC-015 | ASML EUV | https://www.asml.com/en/products/euv-lithography-systems | EUV source, optics, vacuum and wafer stage | Vendor description; technical performance needs independent context |
| GTCSA-SRC-016 | ASML lithography | https://www.asml.com/en/technology/lithography-principles | Lithography fundamentals | Educational vendor source |
| GTCSA-SRC-017 | TSMC advanced packaging | https://www.tsmc.com/english/dedicatedFoundry/technology/platform_HPC_tech_WLSI | CoWoS, SoIC, InFO and HPC integration | Technology-family and capacity claims are time-sensitive |
| GTCSA-SRC-018 | TSMC process technology | https://www.tsmc.com/english/dedicatedFoundry/technology/platform_smartphone_tech_advancedTech | Process-family and platform overview | Node labels are foundry-specific and not direct physical transistor dimensions |

## Vendor-neutral and open-source research backlog

- RISC-V specifications: https://docs.riscv.org/
- LLVM project and documentation: https://llvm.org/
- MLIR documentation: https://mlir.llvm.org/
- SYCL specification and ecosystem: https://www.khronos.org/sycl/
- OpenCL: https://www.khronos.org/opencl/
- Vulkan: https://www.khronos.org/vulkan/
- CXL Consortium: https://www.computeexpresslink.org/
- PCI-SIG: https://pcisig.com/
- UCIe Consortium: https://www.uciexpress.org/
- Linux kernel documentation: https://docs.kernel.org/
- ONNX Runtime: https://onnxruntime.ai/
- QEMU documentation: https://www.qemu.org/docs/master/
- Open Compute Project: https://www.opencompute.org/

## Required source record fields for future entries

Record stable source ID, organization/author, exact title, URL, source type, publication or revision date, access date, product/architecture scope, relevant claims, claim-level confidence, license/reuse status, and review owner. Preserve archived copies or hashes only where legally permitted.

## Evidence classification

- **Primary:** official specifications, architecture manuals, API references, release notes, standards.
- **Secondary:** peer-reviewed papers, independent technical analyses and reproducible benchmark studies.
- **Tertiary:** press releases, product pages, analyst summaries and marketing materials.
- **Unverified:** forum posts, unattributed claims, inferred specifications or unsourced diagrams.

## Open research questions

1. What are the exact supported accelerator backends and maturity levels across LLVM/MLIR, SYCL, OpenCL, Vulkan, CUDA, HIP, Metal and XLA?
2. Which interconnect capabilities are coherent, peer-to-peer, topology-dependent or vendor-proprietary?
3. How do HBM, DDR, LPDDR, SRAM and cache hierarchies change end-to-end energy and latency?
4. Which packaging and chiplet standards are interoperable in real products?
5. What are the reproducible workload-level comparisons for local AI, robotics, HPC and inference?
6. How do software support windows, security advisories and product lifecycle affect total ownership cost?
7. Which open-source toolchains permit useful prototyping on affordable hardware without implying production parity?
