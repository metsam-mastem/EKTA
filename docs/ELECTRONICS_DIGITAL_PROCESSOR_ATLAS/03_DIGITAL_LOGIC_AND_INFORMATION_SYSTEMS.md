# 03 — Digital logic and information systems

## Number systems and representation
Binary, octal, decimal, hexadecimal and base conversion; unsigned, sign-magnitude, one's-complement and two's-complement; fixed-point scaling, saturation, overflow and rounding; floating-point concepts and exceptional values; character sets, byte order, bit order, packed fields, alignment and serialization; truth tables and canonical Boolean forms.

## Boolean algebra and synthesis
Boolean identities, De Morgan transformations and duality; sum-of-products/product-of-sums; minterms/maxterms; Karnaugh maps and Quine–McCluskey; don't-care conditions, multi-level optimization, factoring and technology mapping; static/dynamic hazards, glitches, fan-in/fan-out, loading and propagation delay.

## Combinational logic
Gates, inverters, buffers, tri-state drivers, multiplexers, demultiplexers, decoders, encoders, comparators, adders, subtractors, ALUs, barrel shifters, parity circuits, priority logic and arithmetic datapaths. Analyze function, delay, area, power, loading, voltage thresholds, noise margin and hazards.

## Sequential logic and state
SR/D/JK/T latches and flip-flops; registers, register files, counters, shift registers, sequence detectors and finite-state machines; Moore/Mealy models; state encoding and illegal-state recovery; setup/hold, clock-to-Q, recovery/removal, skew, jitter and metastability; clock-domain crossing, synchronizers, asynchronous FIFOs and handshake protocols; reset, enable, clock gating and retention.

## Logic families and electrical compatibility
TTL, CMOS, ECL, BiCMOS and historical RTL/DTL/I2L; 4000-series and 74-series variants; open-drain/open-collector, push-pull and tri-state interfaces. Verify VIH/VIL, VOH/VOL, absolute maximum ratings, leakage, output current, rise/fall time, fan-out, power-up state and timing from the exact datasheet. Nominal supply voltage alone does not prove compatibility.

## Memory and programmable logic
SRAM, DRAM, ROM, EEPROM, Flash and emerging nonvolatile memory; address decoding, memory maps, width, latency, refresh, ECC and arbitration; PAL, PLA, GAL, CPLD, FPGA and programmable SoC; LUTs, block RAM, DSP slices, clock resources, I/O banks and configuration security.

## HDL and implementation
Verilog, SystemVerilog and VHDL; RTL, elaboration, lint, simulation, assertions, coverage and formal properties; synthesis, mapping, constraints, timing closure and resource estimation; floorplanning, placement, clock-tree synthesis, routing, extraction and physical verification; gate-level simulation, equivalence and static timing analysis. HDL compilation does not establish physical correctness.

## Timing, power and communications
Propagation/contamination delay, critical paths and slack; setup/hold, I/O delays, clock uncertainty and generated clocks; dynamic/leakage/short-circuit power, switching activity, glitch power, power domains and thermal limits; process/voltage/temperature corners; UART, SPI, I2C, I2S, CAN, LIN, USB, Ethernet, PCIe and memory interfaces; framing, synchronization, arbitration, error detection, retries, line coding, clock recovery and equalization.
