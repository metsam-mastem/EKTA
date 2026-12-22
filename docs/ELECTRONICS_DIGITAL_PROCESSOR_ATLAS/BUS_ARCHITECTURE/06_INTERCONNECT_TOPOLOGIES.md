# 06 — Interconnect topologies and protocol families

## 1. Topology classes

- Shared multidrop: multiple participants share conductors; loading, arbitration and termination are critical.
- Point-to-point: one link between two endpoints; often used for high-speed serial links.
- Daisy-chain: devices are connected sequentially; failure and latency behavior depend on protocol.
- Star/tree: links converge through a central or hierarchical switch/hub.
- Ring: traffic traverses a cyclic path; latency and fault behavior depend on direction and bypass design.
- Mesh/torus: multiple paths support scalable routing but require deadlock and congestion management.
- Crossbar: multiple concurrent input/output paths at higher area and routing complexity.
- On-chip network/fabric: packet or circuit switching connects IP blocks and memory controllers.

## 2. Protocol families by role

Examples include legacy processor/memory buses; SPI, I²C, I3C and UART for embedded peripheral/serial communication; CAN/LIN for automotive/industrial control; USB for host/device connectivity; PCI Express for high-speed point-to-point expansion; Ethernet for packet networking; SATA/SAS for storage; and AMBA AXI/AHB/APB or TileLink for on-chip interconnect.

This list is illustrative, not exhaustive. These protocols are not interchangeable: they differ in topology, roles, electrical layer, transaction model, timing, throughput, discovery, power behavior and software contract.

## 3. Serial versus parallel

Serial describes bit transfer over one or more serial lanes; parallel describes multiple bits transferred over multiple signal paths in a transfer interval. Neither category alone determines speed, complexity, distance, cost or reliability. High-speed serial links require careful channel, equalization, clock recovery and EMI analysis; parallel buses face skew and simultaneous-switching constraints.

## 4. Bridge and adapter behavior

A bridge may translate protocol, address, width, clock, power or security domains. Record buffering, ordering, atomicity, error translation, reset propagation, latency, throughput, isolation and unsupported features. A protocol converter does not necessarily preserve all source-protocol semantics.

## 5. Compatibility record

Compatibility must be checked across protocol revision, endpoint role, electrical levels, connector/pinout, speed modes, clocking, topology, termination, power, firmware/driver support and certification requirements. Connector fit is not proof of electrical or protocol compatibility.
