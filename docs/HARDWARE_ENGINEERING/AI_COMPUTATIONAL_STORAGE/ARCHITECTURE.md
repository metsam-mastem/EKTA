# AICS — System Architecture

**Status:** PROPOSED | **Version:** 0.1.0

## 1. System context

The host remains the system authority. The computational-storage subsystem advertises capabilities and executes only explicitly supported, bounded functions. The host can fall back to conventional NVMe I/O and host-side processing.

```mermaid
flowchart TB
  APP[AI and Data Applications] --> SDK[AICS Host SDK]
  SDK --> RT[Policy and Job Runtime]
  RT --> DRV[OS Driver / Standard NVMe Path]
  DRV --> PCIE[PCIe Fabric]
  PCIE --> SSD[NVMe SSD]
  PCIE --> CSP[Computational Storage Processor]
  CSP --> CTRL[Device Control MCU / SoC]
  CSP --> MEM[Local Working Memory]
  CSP --> ACC[Optional FPGA / Accelerator]
  ACC --> MEM
  CSP --> OBS[Telemetry and Health]
  CTRL --> OBS
  SSD --> DATA[Persistent Model and Dataset Assets]
```

This is a logical topology. It does not assert that every block shares one PCIe endpoint or that peer-to-peer DMA is available on every host.

## 2. Functional planes

### Persistent storage
Commodity NVMe SSD stores model files, indexes, datasets, manifests and logs. Filesystem and NVMe namespaces remain host-managed in v0.1. Integrity uses filesystem checks, content hashes and explicit model/index manifests. No undocumented SSD firmware modification is permitted.

### Device compute
Host CPU is the reference implementation and correctness oracle. FPGA is optional and introduced only for kernels with a measured offload case. Prefer fixed-function operations over arbitrary device-side code execution. Each accelerator function declares input/output format, limits, alignment, memory requirements, version and error behavior.

### Volatile working memory
Device-local DRAM/DDR or accelerator memory holds bounded buffers and intermediate data. Host RAM remains available as a staging/fallback path. KV cache is not assumed to reside on the storage device; placement is a separate measured memory-tiering decision. Persistent storage is never represented as byte-addressable low-latency memory.

### Control plane
A Linux daemon discovers devices, validates manifests, schedules jobs and exposes a local API. Jobs are authenticated, bounded, observable and cancellable where technically possible. Host fallback is mandatory when a capability is missing, unhealthy or incompatible.

### Data plane
Initial operation: host reads NVMe data and executes the reference kernel.  
Second operation: host transfers bounded buffers to a CSP/FPGA for an offloaded kernel.  
Later operation: evaluate direct/peer-to-peer data movement only on validated PCIe topologies and supported drivers.

## 3. Workload partition

| Workload | v0.1 placement | Offload candidate | Constraint |
|---|---|---|---|
| Model asset storage | NVMe SSD | None | Capacity, integrity, sequential throughput |
| Model loading | Host + NVMe | DMA/staging optimization | End-to-end load time |
| Vector index build | Host CPU | FPGA/GPU after profiling | Random I/O, index format |
| Vector similarity | Host CPU reference | FPGA fixed kernel | Numerical equivalence, batch size |
| Metadata filtering | Host CPU | FPGA fixed kernel | Selectivity and transfer overhead |
| Compression | Host CPU | FPGA | Codec compatibility and energy |
| Quantization transforms | Host CPU | FPGA | Format and numerical error bounds |
| LLM matrix operations | GPU/NPU/CPU | Not in v0.1 | Compute and memory bandwidth |
| KV cache | Host/accelerator memory | Separate future study | Capacity, latency, write endurance |

## 4. Interfaces
- Host discovery/management: standard PCIe/NVMe enumeration plus documented device interface.
- Storage: standard NVMe block I/O.
- AICS application interface: versioned local SDK/API with backend-specific adapters.
- Accelerator interface: function manifest plus explicit buffer descriptors.
- Telemetry: temperature, power where available, memory use, queue depth, errors, job duration and bytes transferred.
- Firmware update: signed image, compatibility check, explicit operator authorization and recovery path.

The AICS API is a project adapter boundary. It must not be labelled SNIA Computational Storage API-conformant until mapped and tested against the exact published specification.

## 5. Performance model

T_total = T_submit + T_transfer_in + T_queue + T_compute + T_transfer_out + T_sync

Offload is useful only when the complete path beats the host baseline for the target workload. Report median and tail latency, throughput, CPU utilization, energy per operation, transfer volume, thermal steady state and failure behavior.

## 6. Reliability and safety
- Enforce declared memory, input-size, execution-time and power limits.
- Reject invalid descriptors, stale manifests and unsupported function versions.
- Design firmware rollback/recovery before field update.
- Observe thermal throttling and over-temperature behavior.
- Document reset, cancellation and partial-result semantics.
- Preserve host fallback correctness.
- No direct electrical actuation or device programming in the first prototype.

## 7. Deployment profiles
1. CSP-DK: external FPGA/SoC development board + NVMe SSD; first engineering prototype.
2. CSP-AIC: custom PCIe accelerator card with compute and local memory; second-stage hardware.
3. CSD-INT: integrated computational storage drive; later feasibility gate.
4. CSD-EDGE: low-power edge storage/compute module; separate thermal and power profile.

## 8. Key risks

| Risk | Mitigation |
|---|---|
| PCIe P2P unavailable or topology-limited | Host-staged fallback; topology qualification |
| Offload slower than host | Profile first; require end-to-end break-even |
| FPGA memory bandwidth bottleneck | Model bandwidth and buffer reuse |
| SSD endurance impacted by cache writes | Keep transient writes off SSD; endurance budget |
| Firmware/driver complexity | Host reference path and narrow device ABI |
| Thermal throttling | Instrument sustained-load tests |
| Vendor lock-in | Versioned backend adapters and open host API |
| Security exposure | Signed firmware, least privilege, bounded jobs |
