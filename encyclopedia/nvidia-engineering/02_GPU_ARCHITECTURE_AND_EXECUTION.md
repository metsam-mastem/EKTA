# 02 — GPU Architecture and Execution Model

## 1. Conceptual execution hierarchy

CUDA exposes a programming model organized around host and device execution. A host launches kernels; a kernel is executed by many logical threads arranged in blocks and grids. Hardware schedules groups of threads (warps on NVIDIA CUDA GPUs) onto streaming multiprocessors (SMs). The mapping and detailed scheduling implementation vary by architecture and are not fully specified by the programming abstraction.

`Host → kernel launch → grid → thread blocks → threads → warps → SM resources`

A block is a cooperation and resource-allocation unit. Threads in a block may communicate through shared memory and synchronization primitives, subject to API rules. Blocks are generally independently schedulable; do not assume global synchronization inside an ordinary kernel launch.

## 2. Core terms

- **SM (Streaming Multiprocessor):** major GPU execution/resource cluster. Exact subunits and scheduling details are architecture-specific.
- **Warp:** group of threads executed in SIMT fashion. Divergent control flow may reduce effective utilization depending on paths and architecture.
- **Thread block:** logical group assigned to one SM at a time in the conventional CUDA model; resources such as registers and shared memory constrain concurrent residency.
- **Grid:** all blocks launched for a kernel.
- **Occupancy:** ratio or measure of active warps relative to a hardware limit. Higher occupancy is not automatically higher performance.
- **Register pressure:** register demand can limit active warps or cause spilling.
- **Shared memory:** explicitly managed on-chip storage scoped to cooperating threads/blocks according to programming model rules.
- **Global memory:** device memory address space; latency, bandwidth, access pattern and cache behavior matter.
- **Tensor/matrix execution units:** specialized hardware paths for matrix-like operations; supported data types, shapes and accumulation behavior vary by generation.
- **Asynchronous execution:** streams, events, copy engines and CUDA Graphs can overlap or reduce launch overhead when dependencies permit.

## 3. Memory hierarchy analysis

Analyze at least:
1. registers;
2. shared memory / software-managed on-chip storage;
3. L1 and L2 cache behavior;
4. device global memory (e.g. GDDR/HBM by product);
5. host memory and transfer path;
6. peer GPU and network-attached memory paths where supported;
7. persistent storage and staging pipeline.

Do not collapse virtual address unification, physical memory sharing, cache coherence, peer access and zero-copy into one concept. They are distinct capabilities with device-, driver- and topology-dependent constraints.

## 4. Performance ceilings

A first-order roofline model estimates an upper bound:

[
P leq min(P_{peak}, B 	imes I)
]

where (P) is attainable operation rate, (P_{peak}) is peak compute throughput, (B) is relevant memory bandwidth, and (I) is arithmetic intensity (operations per byte transferred at the selected memory boundary).

This model is an estimate, not a benchmark. It omits launch overhead, synchronization, cache reuse, instruction mix, occupancy, dependency chains, irregular access, communication, power and thermal limits.

A simple kernel time model:

[
T approx T_{launch}+T_{compute}+T_{memory}+T_{sync}+T_{communication}
]

Terms overlap in pipelined execution; summing them is a conservative conceptual decomposition, not an exact universal equation.

## 5. Parallelism and synchronization

Distinguish:
- data parallelism;
- task parallelism;
- instruction-level parallelism;
- pipeline parallelism;
- model/tensor parallelism;
- multi-GPU and multi-node parallelism.

Correctness requires explicit ordering and visibility guarantees. Use documented synchronization primitives and memory semantics. A race-free result cannot be inferred merely because a kernel appears deterministic in a small test.

## 6. Numerical execution

Hardware may support multiple precision formats and mixed-precision paths. For each operation record:
- input, intermediate and accumulation types;
- rounding mode where documented;
- reduction order and determinism guarantees;
- saturation/overflow behavior;
- denormal/subnormal handling where relevant;
- tolerance and error metric.

Floating-point addition is not associative: ((a+b)+c) can differ from (a+(b+c)). Parallel reductions can change summation order. A result can be mathematically plausible but numerically unstable.

## 7. Architecture investigation checklist

1. Identify exact GPU SKU, board, revision and compute capability.
2. Record driver, toolkit, compiler and OS.
3. Read matching architecture and tuning guide.
4. Query device properties using supported tools/APIs.
5. Inspect kernel launch configuration and resource usage.
6. Profile memory throughput, cache behavior, occupancy, stalls and instruction mix.
7. Compare a baseline, a tuned version and a CPU/reference implementation.
8. Preserve source, binary, inputs, logs and measurement environment.

Do not reverse-infer secret SM internals, transistor layout or undocumented scheduling from timing alone. Label observed behavior as observation, not architectural fact.
