# 05 — Control and timing engineering

## 1. Scope

Control signals qualify transactions and coordinate state. Timing signals establish when data/control are sampled or when state transitions occur. Depending on architecture, these functions may be dedicated wires, sideband signals, packet fields or internal protocol state.

## 2. Common signal classes

Read/write and byte-enable qualifiers; request/grant, ready/valid, acknowledge and wait-state signals; chip-select, target-select and output-enable; clock, strobe, source-synchronous clock and forwarded clock; reset, power-good, enable and wake; interrupt, event, doorbell and message-signaled interrupt; bus request/release, lock, atomic and ordering controls; error, parity, ECC, retry and fault indicators; debug, trace and test controls.

Signal names and polarity are protocol-specific; never infer behavior from a familiar label alone.

## 3. Timing contract

Capture clock frequency/range, duty cycle, edge, setup/hold, pulse width, skew, jitter, propagation delay, clock-to-output, turnaround, reset assertion/deassertion and recovery/removal. Identify source-synchronous versus system-clock timing and asynchronous crossings.

## 4. Clock-domain crossing

Asynchronous inputs and cross-domain handshakes require explicit CDC treatment. Identify synchronizers, asynchronous FIFOs, handshake protocols, reset-domain crossings, metastability assumptions and constraints. A simulator's lack of visible failure does not prove CDC safety.

## 5. Arbitration and flow control

Document priority, fairness, starvation bounds, preemption, backpressure, buffering, timeout and deadlock avoidance. For multi-initiator systems, identify ownership and ordering rules, including atomic operations and exclusive access.

## 6. Reset and recovery

Define reset sources, polarity, sequencing, minimum pulse width, asynchronous/synchronous behavior, reset-domain dependencies, link retraining, state loss, retry and recovery. Reset must not create unintended bus contention or partial power states.

## 7. Verification

Use timing analysis, CDC/RDC analysis, protocol assertions, state-machine coverage, fault injection and measured timing margins. Record exact clock constraints, tool versions, assumptions and unresolved waivers.
