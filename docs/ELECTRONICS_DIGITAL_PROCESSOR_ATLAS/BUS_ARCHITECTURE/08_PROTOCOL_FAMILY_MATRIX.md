# 08 — Protocol family engineering matrix

**Scope:** protocol-family orientation, not a substitute for controlled specifications.  
**Maturity:** RESEARCHED_PARTIAL; exact revision and implementation profiles must be recorded per design.

## 1. Embedded peripheral interfaces

| Family | Typical topology / roles | Core engineering concerns | Common misuse to prevent |
|---|---|---|---|
| I²C | Shared two-wire bus; controller/target roles; multi-controller variants exist | Open-drain signaling, pull-up sizing, bus capacitance, address conflicts, clock stretching, rise time, bus recovery | Treating it as push-pull GPIO or assuming all devices share voltage/timing limits |
| SPI | Usually controller plus selected peripheral(s); chip-select topology varies | Clock polarity/phase, bit order, chip-select timing, MISO contention, mode compatibility, trace length | Assuming one universal SPI transaction framing or standardized connector |
| UART | Asynchronous point-to-point logical link; often through a separate transceiver | Baud tolerance, framing, parity, stop bits, logic-level compatibility, flow control | Equating UART logic pins with RS-232/RS-485 electrical signaling |
| I3C | Controller/target bus with dynamic addressing and enhanced modes | Device capability profiles, legacy coexistence, timing, in-band interrupts, hot-join behavior | Treating I3C as a drop-in electrical/protocol synonym for I²C |

## 2. Industrial and automotive communication

| Family | Typical role | Core engineering concerns |
|---|---|---|
| CAN / CAN FD | Multi-node differential control network | Arbitration, bit timing, termination, transceiver limits, bus loading, fault confinement and frame format |
| LIN | Lower-cost scheduled automotive subnetwork | Master schedule, timing tolerance, transceiver behavior and network wake/sleep |
| RS-485 | Differential physical layer, not a complete higher-level protocol | Termination, biasing, unit loading, common-mode range, cable topology and half/full-duplex direction control |
| Modbus RTU/TCP | Application protocol over serial or Ethernet transports | Transport-specific framing, addressing, timing, register semantics and security boundaries |

## 3. Host, expansion and storage interconnects

| Family | Topology / role model | Core engineering concerns |
|---|---|---|
| USB | Host-controlled tiered topology with hubs and device functions | Speed generation, endpoint model, descriptors, cable/connector, role negotiation and separate USB Power Delivery contract |
| USB Type-C | Reversible connector and configuration/channel system | CC logic, cable identity/capability, orientation, alternate modes and negotiated power; connector alone proves no protocol or power capability |
| PCI Express | High-speed point-to-point serial links assembled into lanes and switched hierarchies | Link training, generation, lane width, equalization, reference clock, reset, enumeration, packet ordering and power management |
| SATA / SAS | Storage interconnect families | Link training, device discovery, transport framing, cable/backplane limits and command model |
| Ethernet | Packet network with PHY and MAC layers | PHY mode, autonegotiation, duplex, line coding, magnetics where applicable, cabling category, MAC framing and network-layer dependencies |

## 4. On-chip and memory interconnects

| Family | Typical use | Core engineering concerns |
|---|---|---|
| AMBA AXI | High-performance on-chip memory-mapped transactions | Independent address/data/response channels, IDs, outstanding transactions, ordering, bursts, backpressure and coherency extensions |
| AMBA AHB | On-chip system interconnect | Pipelining, arbitration, transfer response, burst and bridge behavior |
| AMBA APB | Low-complexity peripheral register access | Setup/access phases, wait states, bridge buffering and low-bandwidth assumptions |
| TileLink | On-chip interconnect with channel/message semantics | Negotiated capabilities, channel dependencies, ordering and implementation profile |
| DDR SDRAM families | Memory controller-to-DRAM channel | Command/address timing, data strobe, training, topology, termination, refresh, rank/bank organization and signal integrity |

## 5. Protocol selection record

For each candidate, record:
- Required endpoints and role compatibility.
- Topology and maximum node/device/lane constraints.
- Electrical/PHY layer and exact voltage thresholds.
- Connector, pinout, cable and channel requirements.
- Throughput, latency, jitter and determinism needs.
- Addressing, discovery, framing and transaction semantics.
- Clocking, reset, training, recovery and power states.
- Error detection/correction, security and isolation.
- Silicon, firmware, driver, operating-system and tool support.
- Exact specification revision, device datasheet revisions and compliance evidence.

## 6. Primary-source policy

The [source register](SOURCE_REGISTER.md) points to standards bodies and protocol maintainers. A protocol name in this matrix is not a revision claim. Before implementation, pin the exact specification and endpoint datasheets; record document revision, implementation profile, errata and applicable sections. Secondary tutorials may explain concepts but cannot override normative specifications or silicon limits.
