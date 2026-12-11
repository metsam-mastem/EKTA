# AICS — Verification and Acceptance Plan

**Status:** PROPOSED; execution state NOT_RUN

## Test environment record
Every run must capture host CPU/RAM/motherboard/PCIe topology; OS/kernel/driver/runtime/compiler/firmware versions; NVMe model/firmware/namespace/filesystem/health; accelerator board/bitstream/memory configuration; input dataset hash/size/format/workload parameters; ambient temperature/cooling/power method; raw output location and test timestamp.

## Acceptance tests

| Test ID | Test | Acceptance criterion | State |
|---|---|---|---|
| AICS-T-001 | NVMe discovery | Correct device identity and namespace reported | NOT_RUN |
| AICS-T-002 | Manifest validation | Valid manifest accepted; malformed/unknown version rejected | NOT_RUN |
| AICS-T-003 | Host reference correctness | Deterministic output matches independent oracle within declared tolerance | NOT_RUN |
| AICS-T-004 | Input boundary | Oversize, malformed and misaligned inputs rejected safely | NOT_RUN |
| AICS-T-005 | Host fallback | Accelerator absent/failing produces correct host result | NOT_RUN |
| AICS-T-006 | Provenance | Input hash and exact runtime/firmware versions recorded | NOT_RUN |
| AICS-T-007 | Accelerator equivalence | Accelerator result meets numerical/error contract | NOT_RUN |
| AICS-T-008 | Break-even | Complete offload path beats host baseline at a declared operating point, or offload is rejected | NOT_RUN |
| AICS-T-009 | Sustained thermal | No unsafe thermal condition; throttling and recovery observable | NOT_RUN |
| AICS-T-010 | Fault recovery | Timeout/reset/invalid descriptor do not corrupt persistent source data | NOT_RUN |
| AICS-T-011 | Security boundary | Unauthorized job and unsigned firmware are rejected | NOT_RUN |
| AICS-T-012 | Reproducibility | Independent rerun reproduces measurements within declared variance | NOT_RUN |

## Benchmark method
Compare identical host-only and offload implementations. Include data transfer, queueing, synchronization and fallback costs. Report p50/p95/p99 latency; throughput and completion time; CPU utilization and host memory; bytes transferred/processed; energy per operation where instrumentation exists; temperature and sustained performance; correctness deviation and error count.

Do not report accelerator kernel time as end-to-end speedup.

## Gate criteria
- G0: workload and correctness oracle defined.
- G1: host reference and contract tests pass.
- G2: development kit and host topology verified.
- G3: accelerator correctness and fallback pass.
- G4: measured break-even and reliability envelope documented.
- G5: custom board design review complete.
- G6: integrated-drive business and engineering case accepted.

If no operating point beats the host baseline after complete-path measurement, offload is FAIL for that workload; retain the host reference and select another workload or architecture.

## Evidence handoff
Store immutable input/configuration manifests, raw logs, analysis scripts, plots, test result, reviewer and commit SHA. A test without this evidence remains NOT_RUN or BLOCKED, never PASS.
