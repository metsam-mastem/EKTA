# ADR-0001 — Modular CSP Before Integrated CSD

**Status:** ACCEPTED AS WORKSTREAM DESIGN BASELINE  
**Date:** 2026-12-11  
**Decision owner:** EKTA project owner (delegated implementation choice under explicit instruction to proceed)

## Context
The initial concept is an AI-focused storage device. An integrated computational storage drive combines persistent flash, storage controller/firmware, compute, volatile memory, PCIe/NVMe interfaces, thermal and power systems. Custom NAND controller development and flash management create high cost and qualification risk before workload value is demonstrated.

## Decision
Start with a modular Computational Storage Processor attached to a commodity NVMe SSD and Linux host. Keep host CPU execution as correctness and fallback baseline. Add FPGA acceleration only after profiling identifies a data-processing kernel whose complete offload path can plausibly outperform host execution.

## Alternatives

| Option | Assessment |
|---|---|
| Custom NVMe SSD with integrated FPGA from day one | Rejected for v0.1: high integration and qualification risk |
| M.2 SSD with a model stored on it | Rejected: storage alone does not provide compute offload |
| CXL memory expander as initial product | Deferred: host/platform ecosystem and memory semantics require qualification |
| Modular CSP + commodity NVMe | Selected: staged risk, replaceable components and measurable baseline |

## Consequences
Positive: reuses commodity storage and available development platforms; enables host-only baseline before accelerator investment; separates software contracts from hardware vendor specifics; reduces custom NAND and firmware scope.

Negative: may incur host transfer and PCIe topology overhead; does not initially deliver a single-drive form factor; performance depends on development kit, host and workload; requires compatibility and thermal qualification.

## Revisit conditions
Revisit integrated CSD only after at least one target workload demonstrates end-to-end benefit; accelerator correctness, reliability and thermal envelope are evidenced; NAND/controller integration path and licensing are established; and unit economics, manufacturability and support costs are assessed.
