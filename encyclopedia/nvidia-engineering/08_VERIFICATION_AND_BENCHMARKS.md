# 08 — Verification and Benchmark Protocol

## 1. Separate correctness from performance

A benchmark is valid only after correctness is established for the tested workload. Report correctness, numerical error, performance, energy and reliability as separate outcomes.

## 2. Benchmark classes

1. Kernel microbenchmarks: launch, arithmetic, memory, synchronization.
2. Library benchmarks: GEMM, FFT, sparse solve, convolution and tensor contraction.
3. Application benchmarks: training, inference, rendering, simulation, analytics.
4. System benchmarks: multi-GPU, multi-node, storage/network and end-to-end pipelines.
5. Engineering validation: physical or analytic reference cases for simulation/geometry.

## 3. Minimum run manifest

Record:
- benchmark ID and source revision;
- exact hardware, GPU SKU/count, CPU, memory, board, interconnect and topology;
- firmware, driver, CUDA toolkit, library, framework and container;
- OS/kernel and compiler flags;
- workload, input data hash, dimensions, shape, batch and sequence length;
- precision, accumulation and deterministic settings;
- warm-up policy, repetition count, run order and cooldown;
- power cap, clock policy, ambient/cooling conditions where available;
- timing method, synchronization boundary and profiler overhead;
- raw samples, summary statistics and failed runs;
- correctness reference and tolerance.

## 4. Statistical reporting

Report median and tail percentiles for latency, not only mean. Include sample count and dispersion (e.g. standard deviation or interquartile range). Do not remove outliers without a declared rule and preserved raw data. Compare equivalent work and quality levels.

Speedup:

[
S=rac{T_{baseline}}{T_{candidate}}
]

Efficiency for parallel scaling:

[
E_p=rac{S_p}{p}
]

where (S_p) is speedup at (p) processing units. State whether the baseline is strong/weak scaling and whether setup, transfer and communication are included.

## 5. Correctness gates

- deterministic unit cases where supported;
- randomized/property-based cases;
- boundary and degenerate inputs;
- comparison to analytic or trusted high-precision reference;
- absolute and relative tolerances;
- overflow, NaN and Inf handling;
- concurrency/race and memory checks;
- reproducibility across repeated runs;
- regression suite across supported software versions.

## 6. Simulation validation gates

- conservation laws and invariants where applicable;
- mesh/time-step refinement;
- solver residual and convergence;
- sensitivity to initial/boundary conditions;
- calibration against measured observations;
- uncertainty bounds;
- cross-solver or analytic reference;
- sim-to-real test where deployment requires it.

## 7. Performance interpretation

Use roofline and transfer-cost estimates to explain bottlenecks, then validate with profiler evidence. Nsight traces and counters are diagnostic evidence; they do not automatically prove application-level benefit. Include profiler overhead and confirm results with unprofiled runs.

## 8. Status vocabulary

Use EKTA's evidence discipline:
- PASS — defined acceptance criteria met with attached evidence;
- FAIL — criteria evaluated and not met;
- NOT RUN — no execution evidence;
- BLOCKED — execution prevented by a recorded dependency or constraint.

No performance or validation PASS without raw evidence, exact configuration and reviewable method.
