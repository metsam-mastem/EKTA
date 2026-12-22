# 04 — Computer and processor engineering

## Computer organization
Stored-program model; instruction/data paths; datapath and control unit; registers, ALU, shifter, status flags and exception paths; Harvard, von Neumann and modified Harvard; memory-mapped I/O, interrupts, DMA, bus arbitration, reset vectors, boot stages, runtime initialization and debug architecture.

## Instruction-set architecture
Instruction formats/encoding, addressing modes, registers and data types; load/store, register-memory and stack models; integer, control-flow, atomic, privileged, vector and floating-point instructions; exceptions, interrupts, privilege levels, memory ordering and synchronization; ABI, calling conventions, object formats, linkers and binary compatibility; versioned ISA extensions.

## Microarchitecture
Single/multicycle and pipelined implementations; in-order/out-of-order, superscalar issue and retirement; branch prediction, speculation, reorder buffers, register renaming and scheduling; SIMD, vector, VLIW, systolic and dataflow approaches; pipeline hazards, forwarding, stalls, precise exceptions and recovery; performance counters, IPC, CPI, throughput and workload characterization.

## Memory hierarchy and interconnect
Registers, caches, scratchpad, main memory and persistent storage; cache mapping, replacement, write policies, coherence and consistency; TLB, paging, virtual memory, MMU, MPU and IOMMU; DRAM channels/ranks/banks/timing/refresh; memory controllers, on-chip networks, crossbars, rings, meshes, coherent fabrics, chiplet links, DMA and interrupt controllers.

## Processor and accelerator classes
CPU, MPU, MCU, application processor, DSP, GPU, NPU/AI accelerator, network/packet/crypto/storage processor, FPGA soft core, hard processor system and heterogeneous/chiplet systems. Separate product category, ISA, microarchitecture, accelerator blocks, integration level, package and software-visible interface. Device-specific cataloging remains in the Semiconductor Atlas.

## Performance, power and thermal
Workload selection and reproducible benchmarks; latency, throughput, utilization, scaling, memory bandwidth and contention; Amdahl's law, parallel efficiency and roofline reasoning; DVFS, clock/power gating, thermal throttling and energy per operation; power/performance/area trade-offs. Distinguish theoretical peak from sustained measured performance.

## Security and reliability
Secure boot, root of trust, key storage, privilege separation, memory isolation, debug authentication, fault models, ECC/parity, lockstep, watchdogs, reset supervision, side-channel classes, speculative execution risks, firmware integrity, rollback protection and recovery.

## Software/toolchain boundary
Assemblers, compilers, linkers, loaders, debuggers, profilers and disassemblers; cross-compilation, sysroots, BSPs, startup code and linker scripts; instruction-level simulation, emulation, cycle-accurate models and hardware debug. These are distinct evidence levels.

## Processor design flow
Requirements → ISA/architecture → microarchitecture → RTL → verification → synthesis → physical design → timing/power closure → tape-out → bring-up → post-silicon validation. Each stage has separate artifacts and exit criteria.
