# AICS — Implementation Plan and WBS

**Status:** PROPOSED | **Planning baseline:** 0.1.0

## Phase 0 — Workload and platform characterization
- 0.1 Select one target workload (recommended: vector filtering/search preprocessing).
- 0.2 Establish host-only baseline on a documented Linux host and NVMe SSD.
- 0.3 Capture data size, access pattern, batch size, latency distribution and CPU cost.
- 0.4 Define numerical correctness and acceptable output deviation.
- Exit: workload specification and repeatable baseline artifact.

## Phase 1 — Software reference runtime
- 1.1 Define capability manifest and job descriptor schemas.
- 1.2 Implement device-independent host reference kernel.
- 1.3 Implement local job API, bounded queue and cancellation semantics.
- 1.4 Add provenance, structured errors and telemetry.
- 1.5 Add unit, contract, negative and reproducibility tests.
- Exit: software-only acceptance tests pass.

## Phase 2 — Development-kit integration
- 2.1 Select FPGA/SoC development kit based on interface, toolchain, RAM, Linux support and power.
- 2.2 Verify PCIe topology and driver support.
- 2.3 Implement one fixed-function accelerator kernel.
- 2.4 Implement explicit buffer transfer and host fallback.
- 2.5 Compare host and accelerator outputs.
- Exit: functional equivalence and end-to-end benchmark evidence.

## Phase 3 — Performance and reliability characterization
- 3.1 Sweep input sizes, batch sizes and concurrency.
- 3.2 Measure p50/p95/p99, throughput, CPU, power and thermal steady state.
- 3.3 Test device reset, timeout, invalid descriptor and accelerator fault.
- 3.4 Quantify break-even point and energy per operation.
- Exit: documented operating envelope and go/no-go decision.

## Phase 4 — Custom board feasibility
- 4.1 Freeze interface and electrical requirements.
- 4.2 Create schematic, power tree, clock/reset plan and PCIe constraints.
- 4.3 Complete SI/PI, thermal, DFM/DFT and compliance reviews.
- 4.4 Build a small engineering batch only after design review.
- Exit: reviewed design package; fabrication requires a separate approval.

## Phase 5 — Integrated drive feasibility
- 5.1 Compare CSP card vs CSD integrated architecture.
- 5.2 Assess NAND controller access/licensing, firmware ownership and qualification.
- 5.3 Evaluate SNIA/NVMe interface mapping and interoperability.
- 5.4 Build cost, supply-chain, support and lifecycle model.
- Exit: evidence-backed product architecture decision.

## Work packages

| WP | Deliverable | Dependency | Gate |
|---|---|---|---|
| WP-00 | Workload specification | None | G0 |
| WP-01 | Host baseline harness | WP-00 | G1 |
| WP-02 | Schemas and host runtime | WP-00 | G1 |
| WP-03 | Development kit evaluation | WP-00 | G2 |
| WP-04 | Accelerator kernel and adapter | WP-02, WP-03 | G3 |
| WP-05 | Reliability/performance report | WP-04 | G4 |
| WP-06 | Custom board feasibility | WP-05 | G5 |
| WP-07 | Integrated CSD decision | WP-06 | G6 |

## Resource policy
Reuse commodity NVMe storage and available development hardware before custom PCB. No purchase, paid tool, cloud resource, fabrication or component order is authorized by this plan. Prefer open toolchains and portable host-side software. Pin toolchain versions and preserve license notices.
