# 03 — Address bus engineering

## 1. Definition

An address bus or address path conveys the location, register, target or route associated with a transaction. In a classic parallel system it may be a dedicated set of address lines. In modern fabrics the address may be carried as fields in a packet or transaction request.

## 2. Address-space dimensions

Keep separate: architectural virtual address width; implemented virtual-address width and canonical-address rules; physical address width; bus/interface address width; peripheral register address width; address granularity and byte addressing; memory-mapped versus port-mapped I/O; address-space identifiers, process IDs and protection domains.

A nominal N-bit address field does not automatically imply that all 2^N locations are implemented, reachable, populated or available to software.

## 3. Decode and mapping

Record address ranges, alignment, region size, aliases, reserved holes, access permissions, cacheability, shareability, security attributes and target selection. Distinguish full decode from partial decode and document intentional mirroring/aliasing. For bridges, define address translation windows, offsets, width truncation/extension and error behavior.

## 4. Memory and peripheral maps

A memory map should identify base address, limit/size, access width, read/write behavior, reset value, side effects, privilege/security, endianness and documentation source. Register maps additionally require bit fields, reserved-bit rules, write-one-to-clear/set semantics, read side effects and atomic access constraints.

## 5. Translation and protection

MMUs, IOMMUs, TLBs, MPU regions, page tables and interconnect firewalls are different mechanisms. Record translation stage, granularity, permissions, fault reporting, invalidation and DMA address ownership. Do not equate CPU virtual addresses with DMA/bus addresses.

## 6. Capacity calculations

For a byte-addressed space with N implemented address bits, theoretical addressable byte count is 2^N. This is an upper bound only; physical decode, reserved ranges, memory population, translation and device limits may reduce usable capacity.

## 7. Failure modes and verification

Test aliasing, overlap, decode priority, unmapped access, misalignment, truncation, translation faults, privilege violations, DMA isolation, boundary addresses and reset defaults. Use address-map linting, formal assertions, bus-functional models and read-only hardware inspection where safe.
