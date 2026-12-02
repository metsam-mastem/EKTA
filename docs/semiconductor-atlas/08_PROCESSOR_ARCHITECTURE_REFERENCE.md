# 08 — Processor architecture reference

## 1. Architectural layers

A processor record must separate at least five layers:

1. **ISA / Programmer-visible architecture:** instructions, registers, memory model, exceptions, privilege, atomic operations and binary compatibility.
2. **Microarchitecture:** pipeline, issue/dispatch, execution units, branch prediction, reorder structures, caches and implementation-specific behavior.
3. **Physical implementation:** transistor technology, clock/power distribution, floorplan, die/package, process and thermal characteristics.
4. **System integration:** memory controllers, buses, interrupts, DMA, peripherals, power domains, boot and security.
5. **Software ecosystem:** ABI, compiler, assembler, linker, runtime, operating system, firmware, debugger and toolchain support.

ISA compatibility does not imply identical microarchitecture, performance, power or peripheral integration.

## 2. ISA classification

Capture:
- ISA family and exact revision/profile.
- Base integer/operation set and optional extensions.
- Register file and architectural state.
- Instruction encoding and endianness rules.
- Address-space and virtual-memory model.
- Memory ordering and atomicity.
- Exception, interrupt and privilege model.
- ABI and calling convention only when the exact ABI is specified.
- Binary compatibility and implementation restrictions.

Families to research include x86/IA-32 and x86-64; Arm A/R/M profiles and AArch64; RISC-V base and extensions; Power ISA; MIPS; SPARC; 68k; 6502; Z80; 8051; AVR; PIC; Xtensa; ARC and proprietary DSP/MCU architectures. This list is not a ranking and not all items are equivalent abstraction levels.

## 3. Microarchitecture

Record:
- Pipeline stages and issue width, if officially disclosed.
- In-order/out-of-order execution.
- Scalar, superscalar, SIMD and vector execution.
- Branch prediction and speculation behavior.
- Reorder buffer, reservation stations and load/store queues where documented.
- Integer, floating-point, vector, crypto and specialized execution units.
- Cache levels, sizes, associativity, line size, inclusion policy and coherence.
- TLB hierarchy and page sizes.
- Hardware threads, core clusters and heterogeneous core roles.
- Frequency states, boost conditions and power management.
- Security mitigations and implementation errata.

Do not reverse-infer undocumented implementation details from benchmark behavior and present them as fact.

## 4. Memory and interconnect

Distinguish:
- Architectural address width from physical address width.
- Register width from data path and external bus width.
- Cache capacity from system memory capacity.
- Memory controller from memory PHY.
- Coherent from non-coherent interconnect.
- On-die fabric from package-level die-to-die links.
- Memory technology support from exact qualified module compatibility.

Capture memory standards, supported speeds, channel/rank limits, ECC mode, training requirements, topology and official board/vendor qualification where available.

## 5. Interrupts, DMA and peripherals

For MCUs and SoCs, record interrupt controller type, priority model, nesting, latency conditions, DMA channels, request routing, descriptor model, cache coherency and peripheral clock dependencies. Peripheral presence in a family marketing page does not establish that every exact order code exposes the same peripheral or pin mapping.

## 6. Boot, reset and debug

Capture:
- Power rails and sequencing.
- Reset sources and timing.
- Boot ROM and boot-source selection.
- Boot straps and fuses.
- Secure boot chain and root-of-trust boundary.
- Debug access ports, authentication and lock states.
- JTAG/SWD/BDM/UPDI/ICSP/ISP or vendor bootloader specifics.
- Recovery mode, lifecycle state and irreversible provisioning risks.

Never recommend mass erase, fuse programming, debug unlock or boot configuration changes without exact part identification, documented consequences and a backup/recovery plan.

## 7. Performance interpretation

A clock frequency or core count is not a complete performance metric. Record benchmark name/version, compiler, workload, memory configuration, power/thermal conditions and source. Compare only equivalent workloads and disclose normalization. Separate peak theoretical throughput from sustained application performance.

## 8. Processor record review checklist

- ISA and exact revision supported by a primary source.
- Microarchitecture claims separated from ISA claims.
- Core/cluster topology and cache details are variant-specific.
- Memory and IO capabilities tied to exact product code.
- Power/thermal numbers include conditions.
- Errata and stepping are recorded.
- Toolchain and OS support are versioned.
- Security/debug limitations are documented.
