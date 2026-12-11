# 08 — Bus and interconnect architecture

**Status:** PROPOSED / ENGINEERING BASELINE  
**Version:** 0.1.0  
**Owner:** EDPA, integrated with HES

## 1. Purpose

Define a reusable engineering model for information-transfer buses, address spaces, control/timing signals, physical interconnects and electrical power-distribution paths. Scope includes CPU/MCU/SoC systems, memory subsystems, expansion backplanes, PCB-level links, embedded devices and board power networks.

This is an architecture baseline, not a claim that every protocol, device or electrical design has been catalogued or validated.

## 2. Terminology and non-equivalence

- **Bus:** a shared or logically coordinated communication resource connecting agents, targets or functional blocks. Physical implementation may be parallel wires, serial lanes, switched links or an internal fabric.
- **Interconnect:** the broader set of point-to-point links, shared buses, switches, bridges, fabrics, crossbars and routing structures.
- **Protocol:** rules for transactions, ordering, framing, flow control, error handling and state transitions.
- **Interface:** the boundary between components, including electrical, timing, protocol and software-visible contracts.
- **Power-distribution network (PDN):** conductors, planes, cables, connectors, regulators, protection and decoupling that deliver electrical energy. It is not a data bus.
- **Power bus:** a distribution path or common supply rail carrying electrical power. Its ratings and safety constraints differ fundamentally from signal-bus rules.

The classic system-bus decomposition into data, address and control is a useful teaching and design model. It is not universal: modern systems may use multiplexed signals, packetized links, split transactions, coherent fabrics, memory channels or integrated on-die networks.

## 3. Functional decomposition

1. **Data path:** payload transfer, width, lane mapping, encoding, byte enables and integrity.
2. **Address path:** address generation, address-space definition, decoding, translation, routing and target selection.
3. **Control and timing:** read/write intent, request/grant, ready/valid, interrupts, reset, clocks, ordering and transaction completion.
4. **Power distribution:** input sources, conversion, rails, return paths, sequencing, protection, monitoring and load transients.
5. **Interconnect fabric:** topology, bridges, switches, arbitration, buffering, routing, isolation and coherency.
6. **Software contract:** register maps, memory maps, device discovery, drivers, APIs, DMA ownership and error reporting.

These are functional views. A particular implementation may combine, multiplex or distribute them across separate physical interfaces.

## 4. Architecture classification axes

| Axis | Values / examples |
|---|---|
| Scope | on-die, package, board, backplane, cable, rack, system |
| Topology | shared multidrop, point-to-point, daisy-chain, star, tree, ring, mesh, crossbar, switched fabric |
| Signaling | single-ended, differential, optical, radio |
| Transfer | parallel, serial, packetized, streaming |
| Direction | simplex, half-duplex, full-duplex |
| Timing | synchronous, source-synchronous, asynchronous, mesochronous, plesiochronous |
| Access | single initiator, multi-initiator, centralized or distributed arbitration, scheduled |
| Payload semantics | memory-mapped, port-mapped, message-based, stream-oriented |
| Coherency | non-coherent, I/O coherent, cache coherent |
| Power | independent supply, shared rail, bus-powered, point-of-load conversion |

Do not treat values from different axes as mutually exclusive alternatives.

## 5. Transaction model

A generic transaction may contain initiator, target, operation, address or route, payload, byte enables, attributes, ordering domain, transaction ID, protection/security attributes, completion status and error metadata.

A generic lifecycle is request → admission/arbitration → route/decode → transfer → response/completion → retirement. Real protocols may combine or reorder phases; protocol-specific state machines remain authoritative.

Document outstanding transactions, ordering guarantees, atomicity, retries, timeout behavior, backpressure, deadlock/livelock prevention, reset recovery and error containment.

## 6. Electrical and physical contract

Every physical interface record must specify, where applicable: signal names and direction; pin mapping and connector orientation; logic family, I/O standard, voltage thresholds and absolute maximum ratings; signaling mode, impedance and termination; edge rate, clock relationship, setup/hold, skew and jitter; drive strength, fan-out and loading; ESD/EMC/isolation constraints; return-current path and cable limits.

Never infer compatibility from connector shape, protocol name or nominal voltage alone. Check exact device datasheets, revisions and board implementation.

## 7. Detailed specifications

- [Data bus engineering](BUS_ARCHITECTURE/02_DATA_BUS.md)
- [Address bus engineering](BUS_ARCHITECTURE/03_ADDRESS_BUS.md)
- [Power bus and PDN engineering](BUS_ARCHITECTURE/04_POWER_BUS.md)
- [Control and timing engineering](BUS_ARCHITECTURE/05_CONTROL_AND_TIMING_BUS.md)
- [Interconnect topologies and protocol families](BUS_ARCHITECTURE/06_INTERCONNECT_TOPOLOGIES.md)
- [Protocol family engineering matrix](BUS_ARCHITECTURE/08_PROTOCOL_FAMILY_MATRIX.md)
- [Bus and PDN calculators](BUS_ARCHITECTURE/09_CALCULATORS_AND_MODEL_LIMITS.md)

## 8. Architecture workflow

1. Define system boundary, use cases, endpoints and operating environment.
2. Identify payload, addressing, control, timing, power and safety requirements.
3. Select topology and protocol separately; justify trade-offs.
4. Verify exact endpoint compatibility and source revisions.
5. Calculate throughput, latency, loading, power, thermal and worst-case margins.
6. Define reset, fault, timeout, hot-plug and recovery behavior.
7. Model or simulate where suitable; record assumptions and model limits.
8. Review schematic/layout, return paths, SI/PI, EMC and thermal constraints.
9. Verify with appropriate instruments, fixtures and calibrated procedures.
10. Link requirements, design revisions, tests, measurements and evidence.

## 9. EKTA ownership

EDPA owns cross-domain bus theory and architecture classification. HES owns the hardware design lifecycle and tool adapters. Semiconductor Atlas and EID retain canonical device/component identity. PESA owns detailed power conversion and supply design. UEIL owns laboratory and execution boundaries.

Reuse existing taxonomy identifiers and relation predicates. No parallel component registry or new top-level taxonomy is introduced.

## 10. Maturity and acceptance

A conceptual architecture document or calculator output is not a physical test result. BAIE now includes first-order throughput, address-capacity, DC path-drop and capacitor-transient estimates; their assumptions and limits are explicit. Acceptance requires clear separation of data/address/control from power distribution, explicit classification axes and transaction model, dedicated engineering references, a machine-readable interface contract, cross-links into EDPA/HES and verification requirements that distinguish simulation from measurement.
