# 02 — Data bus engineering

## 1. Definition

A data bus is the path or logical channel used to transfer payload values between system agents. Its implementation may be a parallel group of conductors, serial lanes, packet payloads or an internal datapath.

## 2. Width and throughput

For a parallel bus, width is commonly expressed in bits transferred per beat.

- Raw bit rate = transfers per second × bits per transfer.
- Raw byte rate = raw bit rate / 8.

For a serial link, aggregate raw rate depends on lane rate and lane count. Usable payload throughput is lower after line coding, framing, protocol headers, flow control, retries and idle periods. State whether a rate is per lane, aggregate, raw, encoded or application payload.

Do not infer processor register width, ISA width, memory capacity or address width from data-bus width. These are separate architectural properties.

## 3. Parallel data bus concerns

Shared direction and bus turnaround; tri-state enable/disable timing and contention prevention; fan-out, capacitive loading, trace length, skew and simultaneous switching noise; byte enables, lane mapping, alignment and partial writes; termination, reference plane and return-current continuity; setup/hold margins.

## 4. Serial data path concerns

Lane count, lane mapping, polarity and differential impedance; encoding, scrambling, framing and clock recovery; link training, equalization and lane deskew; flow control, buffering, replay/retry and error detection/correction; link state, power state and wake/recovery behavior.

## 5. Data semantics

Document endianness at the software/data representation boundary; do not confuse endianness with wire lane order or bit serialization order. Document signedness, packing, alignment, atomicity, byte enables, integrity checks and transformations performed by bridges.

## 6. Failure modes

Contention, crosstalk, skew, setup/hold violation, metastability at clock-domain crossings, bit errors, framing loss, lane reversal, buffer overflow/underflow, stale data and incorrect endian/lane interpretation.

## 7. Verification

Use static timing analysis where applicable, protocol assertions, simulation, signal-integrity analysis, oscilloscope/logic-analyzer measurements, BER or error counters, traffic stress and boundary-condition tests. Capture instrument bandwidth/sample rate, probe/loading effects, calibration state and environmental conditions.
