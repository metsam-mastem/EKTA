# 01 — NVIDIA Ecosystem and Technical Stack

**Status:** research map; not a product availability guarantee.

## 1. Layered system view

| Layer | NVIDIA technologies / examples | Engineering responsibility |
|---|---|---|
| Silicon and systems | GPU architectures, Grace CPU, DGX systems, networking and accelerator platforms | Execute compute, move data, supply power/cooling and expose device capabilities |
| GPU programming | CUDA, CUDA C++, CUDA Python, NVRTC, compiler/toolchain components | Express kernels, control execution, compile and dispatch workloads |
| Math and domain libraries | cuBLAS, cuBLASLt, cuSOLVER, cuSPARSE, cuFFT, cuRAND, cuTENSOR, cuDNN and CUDA-X libraries | Reuse tuned kernels and domain-specific algorithms |
| Performance and correctness tools | Nsight Systems, Nsight Compute, Nsight Graphics, Compute Sanitizer, CUPTI | Trace, profile, debug, inspect counters and diagnose correctness/performance |
| AI frameworks and runtimes | CUDA integrations, TensorRT, TensorRT-LLM, Triton Inference Server, NeMo ecosystem | Train, optimize, serve and operate models |
| Data and analytics | RAPIDS, cuDF, cuML, cuGraph, accelerated data pipelines | GPU-accelerated data preparation, analytics and graph workloads |
| Simulation and graphics | RTX technologies, OptiX, Omniverse libraries, OpenUSD, PhysX, Warp, PhysicsNeMo | Render, simulate, reconstruct and build digital worlds |
| Robotics and physical AI | Isaac Sim, Isaac Lab, Isaac ROS and related simulation/workflow libraries | Simulate robots, sensors, environments, policies and synthetic data |
| HPC and communication | NCCL, NVSHMEM, Magnum IO, GPUDirect technologies, networking stack | Coordinate work and data movement across GPUs, nodes and storage |
| Edge and embedded | Jetson platform, DeepStream, TensorRT and embedded CUDA ecosystem | Deploy accelerated perception and inference under power/thermal constraints |

Names and product boundaries evolve. A technology may be open source, source-available, binary SDK, cloud service or proprietary product; classify each separately.

## 2. Functional dependency graph

`Application / scientific model`
→ framework or domain API
→ library / compiler lowering
→ CUDA runtime and driver interface
→ GPU kernel execution
→ memory hierarchy and interconnect
→ silicon, board, system and cooling.

Cross-cutting services: profiling, telemetry, security, packaging, version compatibility and deployment.

A performance claim must identify which layer is responsible. For example, an inference speedup may arise from graph fusion, quantization, kernel selection, batching, memory layout, compiler specialization or hardware—not from a single generic “GPU acceleration” effect.

## 3. Architecture families and boundaries

NVIDIA GPU generations and product segments differ in compute capability, execution resources, memory type/capacity/bandwidth, interconnect, supported instructions, power envelope and software support. Always record the exact GPU name, compute capability, driver, toolkit, firmware and system configuration where applicable.

Do not transfer a tuning recommendation from one generation to another without checking the corresponding programming and tuning guides. Avoid treating “CUDA core count”, theoretical FLOPS, tensor throughput and application performance as interchangeable metrics.

## 4. Software stack compatibility

A deployable stack is a compatibility tuple, not one version number:

`(GPU architecture, driver, CUDA toolkit/runtime, compiler, library, framework, OS, container image, model/artifact)`

Record minimum and tested versions, ABI constraints, supported architectures, precision modes and fallback behavior. “CUDA compatible” does not guarantee every library, extension or binary package is compatible.

## 5. Open-source and licensing classification

For every repository or package, record:
- exact upstream repository and release/tag/commit;
- SPDX/license identifier and any additional notices;
- whether source, binary, model weights, datasets and bundled dependencies have distinct terms;
- supported platforms and hardware;
- experimental/deprecated status;
- whether builds download or link separately licensed components.

A public GitHub repository does not imply that every bundled binary, model, dataset or dependency is under the repository's top-level license.

## 6. Cross-vendor comparison

Compare NVIDIA technologies against equivalent workload capabilities, not names alone. For each comparison capture semantics, supported devices, compiler/runtime, maturity, numerical behavior, debugging, performance evidence, licensing and portability. See EKTA GTCSA workstream for vendor-neutral heterogeneous architecture.
