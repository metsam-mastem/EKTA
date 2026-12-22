# 01 — System bus model

## 1. System boundary

A bus model begins by naming initiators, targets, bridges, controllers, clock/reset sources, power domains and physical boundaries. Typical initiators include CPUs, DMA engines and bus masters; targets include RAM, ROM, peripherals and memory-mapped registers. A bridge may translate protocol, address, width, clock domain or power domain.

## 2. Classic system bus

The classic decomposition is data bus (payload), address bus (location/target) and control bus (transaction coordination). It is useful for introductory and legacy parallel buses. It must not be forced onto packetized or switched interconnects where address and control are encoded in packets or transaction fields.

## 3. Physical versus logical bus

A logical interface can be implemented by dedicated pins, multiplexed pins, differential lanes, packet links or internal fabric. Record separately:
- Logical protocol and transaction semantics.
- Electrical/physical signaling.
- Pinout/connector and routing topology.
- Software-visible programming model.
- Power source and return path.

A USB-C connector does not by itself identify active protocol, negotiated role, lane configuration, voltage/current contract or cable capability.

## 4. Bus participants and roles

Record initiator/requester, target/completer, arbiter, bridge, switch, host/controller, device, endpoint, root complex, memory controller and PHY as distinct roles. Roles are protocol-specific; do not assume “master/slave” is a universal model. Prefer initiator/target or requester/completer where accurate.

## 5. Shared versus switched

A shared multidrop bus has common electrical resources and may require arbitration, tri-state discipline and loading limits. A switched fabric creates multiple links and routes transactions through switches or crossbars. Point-to-point links can improve signal integrity and aggregate concurrency but introduce link training, routing, buffering and topology dependencies.

## 6. Required architecture record

Each bus/interface should identify purpose, scope, endpoints, roles, topology, protocol, physical layer, direction, width/lanes, timing, clock domains, addressing, transaction model, bandwidth, latency, power requirements, error handling, reset/recovery, security, compatibility, source revision and verification status.

Use schemas/bus-interface.schema.json as the initial machine-readable record contract.
