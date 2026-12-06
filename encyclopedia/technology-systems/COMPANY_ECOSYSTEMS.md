# Company and Technology Ecosystem Atlas

**Research baseline: 2026-12-07 | Scope: global computing and semiconductor ecosystem**

This atlas describes each organization by its engineering role. It is not a market-share ranking. Product availability and roadmap statements change; verify exact model, generation, geography and date before making procurement or performance decisions.

## 1. NVIDIA — accelerated computing and AI infrastructure

**Core system:** GPU computing, accelerated libraries, interconnect, AI systems and developer platform.

- Silicon and systems: GPU architectures (including Blackwell), CPU/GPU integration in Grace systems, NVLink/NVSwitch scale-up, high-bandwidth memory and multi-GPU servers.
- Software: CUDA programming model, compiler/toolchain, math and communication libraries, profiling/debugging, inference and training software.
- System layers: GPU microarchitecture → memory hierarchy → NVLink/PCIe networking → CUDA/runtime → AI frameworks → DGX/cloud/edge deployment.
- Ecosystem: server OEMs, foundries, HBM suppliers, networking vendors, model/framework communities and cloud providers.
- Engineering questions: kernel occupancy, data movement, precision, memory bandwidth, inter-GPU collectives, power/thermal limits, software portability and total cost per workload.
- Limits to record: CUDA ecosystem lock-in and migration cost; accelerator availability and power density; benchmark comparability; product-specific feature differences.
- Primary evidence: NVIDIA CUDA Blackwell Tuning Guide, https://docs.nvidia.com/cuda/blackwell-tuning-guide/ ; Blackwell technical overview, https://resources.nvidia.com/en-us-blackwell-architecture

## 2. Intel — CPU platforms, silicon, client/data-center and heterogeneous software

**Core system:** x86 CPU platforms, integrated/discrete graphics, data-center accelerators, FPGA heritage, manufacturing and platform software.

- Silicon: Core and Xeon CPU families; Xe GPU architecture families; AI and FPGA-related product lines must be recorded by generation and lifecycle.
- Software: oneAPI, SYCL, compilers, libraries, profiling and optimization tooling; OpenVINO for inference and deployment.
- System layers: x86 ISA and microarchitecture → cache/memory/I/O → package/platform → firmware and OS → compiler/runtime → applications.
- Engineering questions: instruction extensions, vectorization, NUMA, cache topology, memory channels, PCIe/CXL, power management, GPU execution model and cross-device programming.
- Do not assume oneAPI makes all devices feature-identical; verify supported hardware, backends, APIs and performance per release.
- Primary evidence: Intel Xe GPU Architecture, https://www.intel.com/content/www/us/en/docs/oneapi/optimization-guide-gpu/2025-2/intel-xe-gpu-architecture.html ; oneAPI 2026 release notes, https://www.intel.com/content/www/us/en/developer/articles/release-notes/oneapi-toolkit/2026.html

## 3. Apple — vertically integrated personal computing platforms

**Core system:** tightly integrated silicon, hardware, operating systems, frameworks, developer tools, devices and services.

- Silicon/platform: Apple-designed SoCs for Mac and mobile devices; CPU, GPU, Neural Engine, media, security and memory subsystems vary by chip generation.
- Software: macOS, iOS/iPadOS, frameworks, Metal, Core ML, compiler/toolchain, virtualization and developer ecosystem.
- Architectural focus: power/performance co-design, unified-memory architecture in supported systems, hardware security, platform APIs and native arm64 execution.
- Engineering questions: memory bandwidth and capacity, unified vs discrete memory semantics, scheduling, thermal envelope, API abstraction, compatibility/translation, lifecycle and repairability.
- Boundary: Apple publishes developer-facing platform documentation, but many microarchitectural and manufacturing details are not public. Mark undocumented internals as unknown, not inferred fact.
- Primary evidence: Apple silicon developer documentation, https://developer.apple.com/documentation/apple-silicon ; Hypervisor, https://developer.apple.com/documentation/Hypervisor ; Virtualization, https://developer.apple.com/documentation/virtualization

## 4. Microsoft — operating systems, developer platforms and cloud infrastructure

**Core system:** Windows, developer tools, enterprise software, cloud services and platform integration.

- Software/platform: Windows, Windows kernel and system services, DirectX, .NET, Visual Studio, PowerShell, WSL and Azure.
- Infrastructure: Azure compute/network/storage, AI services and custom silicon initiatives; distinguish public service capability from specific hardware availability.
- Engineering focus: compatibility, API and ABI stability, virtualization, Linux interoperability, fleet management, identity/security, cloud orchestration and developer productivity.
- WSL illustrates a multi-component architecture: Windows-side executables/service, a lightweight VM for WSL 2, Linux distributions and integration interfaces.
- Primary evidence: WSL documentation, https://learn.microsoft.com/windows/wsl ; WSL open-source component overview, https://learn.microsoft.com/windows/wsl/opensource

## 5. Google — AI accelerators, distributed infrastructure and developer ecosystems

**Core system:** search and distributed services, Android, Google Cloud, TPU, AI frameworks and large-scale infrastructure.

- Silicon/compute: TPU ASICs for matrix-heavy machine-learning workloads; topology and host architecture matter as much as peak arithmetic throughput.
- Software: JAX, XLA, TensorFlow, Android, Kubernetes/GKE and cloud-managed AI services.
- Engineering focus: compiler graph lowering, SPMD/distributed execution, accelerator topology, checkpointing, data pipelines, service reliability and fleet scheduling.
- TPU is an application-specific accelerator, not a general CPU replacement; workload fit, compiler support and communication topology must be evaluated.
- Primary evidence: TPU architecture, https://docs.cloud.google.com/tpu/docs/system-architecture-tpu-vm ; TPU overview, https://cloud.google.com/tpu ; JAX AI stack, https://docs.cloud.google.com/tpu/docs/jax-ai-stack

## 6. AMD — CPU/GPU compute and open accelerator software

**Core system:** x86 CPUs, Radeon/Instinct GPUs, adaptive computing portfolio and ROCm software ecosystem.

- Silicon: Zen CPU microarchitectures, chiplet-based products, GPU compute and graphics architectures, memory and I/O integration.
- Software: ROCm, HIP, compilers, libraries and profiling tools; support and maturity vary by product and software release.
- Engineering questions: chiplet interconnect, cache/memory topology, GPU occupancy, compiler portability, multi-GPU fabrics and platform support.
- Comparison with NVIDIA must use identical workload, precision, software version, power and system configuration.

## 7. Arm — processor IP and compute platform ecosystem

**Core system:** licensable CPU architecture/IP, infrastructure compute subsystems and ecosystem enablement.

- Technology: Arm ISA and architecture profiles, Cortex and Neoverse families, coherent interconnect and platform IP.
- Role: Arm commonly licenses architecture/IP and compute subsystem designs; silicon manufacturing and final product integration are performed by licensees/partners.
- Engineering questions: ISA vs microarchitecture distinction, cache coherency, memory ordering, AMBA interfaces, power states, platform firmware and software enablement.
- Primary evidence: Arm Architecture Reference Manual, https://developer.arm.com/documentation ; Neoverse CSS N2, https://developer.arm.com/Compute%20Subsystems/Neoverse%20N2%20Compute%20Subsystem

## 8. Qualcomm — mobile, connectivity and edge compute

**Core system:** mobile SoCs, modem/RF systems, connectivity, embedded/automotive platforms and on-device AI.

- Technology areas: Snapdragon application processors, CPU/GPU/DSP/NPU integration, cellular modem, RF front-end, Wi-Fi/Bluetooth and power management.
- Engineering questions: modem-to-application processor integration, RF coexistence, thermal throttling, camera/ISP pipeline, low-power inference and Android driver support.
- Keep SoC marketing names separate from exact part numbers, regional variants and modem/RF configurations.

## 9. TSMC — pure-play semiconductor manufacturing and advanced packaging

**Core system:** process technology, wafer fabrication, design enablement and advanced packaging.

- Technology: process nodes, transistor structures, design rules, PDKs, yield engineering, lithography integration and 3D packaging.
- Packaging: CoWoS, SoIC and InFO families support different 2.5D/3D integration strategies; do not treat these as interchangeable package labels.
- Engineering questions: PPA, yield, defect density, design-technology co-optimization, HBM integration, interposer size, thermal/mechanical stress and supply capacity.
- Primary evidence: TSMC HPC and 3DFabric, https://www.tsmc.com/english/dedicatedFoundry/technology/platform_HPC_tech_WLSI

## 10. Samsung Electronics — memory, foundry, mobile SoC and devices

**Core system:** DRAM, NAND, HBM, foundry services, mobile processors, display and integrated devices.

- Engineering questions: memory process and packaging, HBM bandwidth/thermal behavior, foundry PDK and yield, memory-controller integration, mobile power/performance and product segmentation.
- Distinguish Samsung Electronics business units and product families; do not collapse memory supplier, foundry and device OEM roles into one capability.

## 11. ASML — semiconductor lithography systems

**Core system:** DUV/EUV lithography equipment, precision optics, light sources, wafer stages, metrology and service ecosystem.

- Engineering stack: laser-produced plasma EUV source → multilayer reflective optics → reticle → vacuum path → precision wafer stage → metrology/control.
- The system depends on a deep supplier ecosystem, including precision optics and specialized subsystems.
- Engineering questions: wavelength, numerical aperture, overlay, throughput, uptime, contamination, vibration, thermal control and process integration.
- Primary evidence: EUV systems, https://www.asml.com/en/products/euv-lithography-systems ; lithography principles, https://www.asml.com/en/technology/lithography-principles

## 12. Amazon Web Services — cloud infrastructure and custom silicon

**Core system:** cloud compute, storage, networking, managed platforms and workload-specific silicon.

- Technology areas: Graviton CPU, Trainium/Inferentia accelerators, Nitro system, EC2, EBS, S3, networking and managed AI services.
- Engineering questions: virtualization offload, instance-to-silicon mapping, network/storage data paths, multi-tenant isolation, observability and cost per useful workload.
- Distinguish AWS service abstractions from underlying hardware and region-specific availability.

## 13. Meta — hyperscale infrastructure and open AI systems

**Core system:** social platforms, AI research and deployment, large-scale data centers, recommendation systems and open model ecosystem.

- Engineering areas: AI training/inference infrastructure, ranking/recommendation, distributed storage, network fabrics, custom accelerator programs and open-source projects.
- Public projects such as PyTorch and selected hardware/software initiatives provide important ecosystem evidence; do not infer that every production system is open or identical to public releases.

## 14. IBM — enterprise computing, mainframes, hybrid cloud and research

**Core system:** mainframe platforms, enterprise infrastructure, systems software, quantum computing research and AI hardware/software.

- Engineering areas: z/Architecture, reliability/availability/serviceability (RAS), virtualization, transaction processing, enterprise security, hybrid cloud and specialized AI accelerators.
- Distinguish production products from research prototypes and roadmap statements.

## 15. Broadcom — networking, connectivity and infrastructure semiconductors

**Core system:** Ethernet switching/routing silicon, connectivity, storage controllers, custom ASICs and infrastructure software.

- Engineering questions: switch ASIC architecture, SerDes, packet buffers, network operating systems, throughput/latency, telemetry and custom silicon supply relationships.

## 16. Synopsys and Cadence — electronic design automation and semiconductor IP

**Core system:** EDA toolchains, verification, implementation, signoff, semiconductor IP and design enablement.

- Engineering lifecycle: RTL entry → simulation/formal verification → synthesis → place-and-route → timing/power analysis → physical verification → signoff.
- These companies are critical to the design toolchain but are not foundries and do not manufacture every chip designed with their tools.

## 17. Micron and SK hynix — memory technology

**Core system:** DRAM, NAND, HBM and memory packaging.

- Engineering questions: memory cell technology, channel organization, bandwidth, latency, capacity, refresh, ECC, thermal envelope, yield and packaging.
- Memory must be modeled as a system hierarchy, not only a capacity number.

## 18. Open technology and standards ecosystem

Track these as distinct non-company or consortium nodes, not as vendors:

- Linux kernel and Linux Foundation projects
- RISC-V International and RISC-V specifications
- Khronos Group APIs (Vulkan, OpenCL and related standards)
- UEFI Forum, PCI-SIG, USB-IF and CXL Consortium
- Open Compute Project
- LLVM, GCC, QEMU, Zephyr, FreeRTOS, Kubernetes, PyTorch and JAX communities

Their role is standards, implementation, interoperability or community governance; each project has its own governance and license.

## Comparative interpretation

- NVIDIA, AMD, Intel and Google overlap in compute but differ in architectures, software stacks, business models and deployment paths.
- Apple emphasizes vertically integrated end-user platforms; Arm is primarily an architecture/IP ecosystem rather than a single device vendor.
- Microsoft and Google operate large software/cloud platforms while also investing in custom infrastructure silicon.
- TSMC and Samsung Foundry manufacture chips; ASML supplies critical lithography equipment; EDA vendors supply design/verification tools; memory vendors supply DRAM/NAND/HBM.
- No organization controls the entire semiconductor value chain. The industry is a network of interdependent specialists.

## Research gaps

This is an ecosystem map, not a complete SKU database. Follow-on records should cover exact CPU/GPU/TPU/SoC families, ISA revisions, package variants, memory standards, software release compatibility, product lifecycle, security advisories, benchmarks, patents, manufacturing nodes and supply-chain dependencies.
