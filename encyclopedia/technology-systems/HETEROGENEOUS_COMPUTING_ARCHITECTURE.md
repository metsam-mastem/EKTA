# Universal Heterogeneous Computing — Reference Architecture

**EKTA architecture research | Status: PROPOSED reference model, not an implemented EKTA runtime**

## 1. Problem statement

Modern systems combine general-purpose CPUs, GPUs, NPUs, DSPs, FPGAs, ASICs, memory tiers and network-attached accelerators. A workload's performance and cost depend on data movement, memory capacity/bandwidth, compiler lowering, runtime scheduling, device topology, power and software support—not only peak operations per second.

A useful reference architecture must describe these resources without assuming a single vendor, ISA, operating system, cloud or accelerator API.

## 2. Layered model

1. **Workload & intent:** task graph, latency/throughput targets, precision, reliability, privacy and cost constraints.
2. **Portable intermediate representation:** typed operations, tensor/data layouts, dependencies and side-effect contracts.
3. **Compiler pipeline:** frontend, graph normalization, optimization, partitioning, lowering, code generation and linking.
4. **Runtime:** device discovery, capability negotiation, memory allocation, synchronization, dispatch, fault reporting and lifecycle.
5. **Scheduler:** placement, queueing, batching, admission control, affinity and deadline/resource policy.
6. **Device adapters:** CPU, GPU, NPU, DSP, FPGA, ASIC and remote accelerator adapters.
7. **Memory fabric:** host/device memory, unified/shared memory where supported, HBM, DRAM, SRAM, cache, persistent storage and explicit transfers.
8. **Interconnect:** on-chip fabrics, coherent links, PCIe, CXL, NVLink-class fabrics, Ethernet/InfiniBand and vendor-specific links.
9. **Observability & verification:** traces, counters, energy/thermal telemetry, correctness checks, reproducible benchmarks and provenance.
10. **Policy & governance:** security domains, permissions, quotas, isolation, license compliance, device trust and human approval for consequential operations.

## 3. Core contracts

### Device capability descriptor

Each adapter should expose a versioned descriptor with:
- vendor, device family, exact model and revision when available;
- ISA/API/backend and supported compiler/runtime versions;
- compute units and execution model;
- memory types, capacity, bandwidth class and coherency semantics;
- supported data types, precision and operations;
- interconnect links and topology;
- power, thermal and reliability telemetry availability;
- supported security/isolation features;
- provenance and evidence references.

Unknown values remain unknown. Do not infer capability from brand or product-family name.

### Workload contract

A workload declares:
- operation graph and dependencies;
- input/output shapes and data types;
- numerical tolerance and determinism requirements;
- latency, throughput and deadline targets;
- memory and transfer constraints;
- privacy, security and data residency constraints;
- energy or cost budget;
- fallback and recovery requirements.

### Adapter contract

An adapter implements capability discovery, allocation, compilation handoff, dispatch, synchronization, telemetry and error normalization. It must not pretend that all devices share the same memory model or execution semantics.

## 4. Scheduling and placement

The scheduler should evaluate a cost vector rather than a single FLOPS score:

`Cost = f(latency, throughput, transfer, memory, energy, reliability, availability, portability, monetary_cost)`

Placement process:
1. Validate workload constraints and data sensitivity.
2. Discover eligible devices and exact capability versions.
3. Reject devices that cannot satisfy hard correctness/security constraints.
4. Estimate compute, transfer, memory and queueing cost.
5. Partition only where dependency and data locality justify it.
6. Dispatch and observe; compare predicted and measured performance.
7. Record decision, device/runtime versions, workload hash and telemetry.
8. Re-plan or fall back on timeout, device loss, thermal throttling or policy violation.

Optimization objectives must be explicit. A latency-first scheduler and a cost-first scheduler may choose different devices.

## 5. Compiler and runtime interoperability

Potential ecosystem interfaces include:
- LLVM/MLIR as compiler infrastructure and intermediate-representation ecosystem;
- SYCL/oneAPI for heterogeneous programming abstractions and implementations;
- OpenCL and Vulkan compute where supported;
- CUDA for NVIDIA-specific capabilities;
- HIP/ROCm for AMD ecosystems;
- Metal for Apple platforms;
- XLA/JAX and framework-specific compilers for TPU-oriented execution;
- ONNX Runtime and vendor execution providers for model inference;
- FPGA toolchains and HLS flows for programmable logic.

These are not interchangeable implementations of one universal standard. Each has different semantics, maturity, licensing, supported devices and performance characteristics. The architecture should use explicit backend adapters and capability tests.

## 6. Memory and data movement

Memory movement is a first-class scheduling concern:
- distinguish address-space sharing from physical memory unification;
- distinguish cache coherence from software-managed consistency;
- track transfer path, bandwidth, latency and synchronization;
- model HBM, DDR, LPDDR, SRAM, cache and persistent memory separately;
- avoid assuming peer-to-peer access or zero-copy behavior without querying the device;
- include checkpointing and recovery costs for distributed workloads.

## 7. Reliability, security and safety

- Device reset/loss must not silently corrupt workload state.
- Compiler and binary artifacts require provenance and integrity checks.
- Untrusted kernels require isolation appropriate to the platform.
- Telemetry and profiling can expose sensitive workload data.
- Accelerator fallback must preserve correctness tolerances.
- Safety-critical workloads require domain-specific assurance beyond performance testing.

## 8. Evaluation plan

Benchmark suites should include:
- scalar/vector CPU workloads;
- dense and sparse matrix operations;
- transformer training and inference;
- image/video processing;
- graph and irregular memory workloads;
- streaming sensor and edge workloads;
- mixed CPU/GPU/NPU pipelines;
- multi-device collectives and distributed checkpointing.

For every run record exact hardware, firmware, driver, OS, compiler, runtime, framework, precision, batch/shape, power mode, cooling, dataset, warm-up, repetitions and measurement method. Report latency distributions and energy per useful result, not only peak throughput.

## 9. Relation to earlier user research

The 2026-11-30 Technology Powerhouse 2040 discussion proposed Universal Heterogeneous Computing with a Universal Runtime, Compiler and Scheduler. This document turns that idea into a vendor-neutral research architecture. It does not absorb or rename ACNF or Hybrid Fabric Lab. Those projects remain independent; future cross-references require explicit decisions and clear ownership.

## 10. Maturity and next gates

- Architecture baseline: documented.
- Prototype: NOT RUN.
- Device adapters: NOT IMPLEMENTED.
- Cross-vendor benchmark: NOT RUN.
- Security review: NOT RUN.
- Production readiness: NOT CLAIMED.

Next gates: define workload IR; select a small open-source prototype scope; implement one CPU backend and one available accelerator backend; add capability negotiation and benchmark harness; compare correctness, portability, energy and performance; publish evidence before any status promotion.
