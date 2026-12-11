# 09 — Bus and PDN calculators: equations, contracts and model limits

**Implementation:** `runtime/ekta_runtime/bus_calculations.py`  
**Tests:** `tests/test_bus_calculations.py`  
**Maturity:** first-order deterministic estimates; no hardware actuation.

## 1. Parallel bus rate

`raw_bits_per_second = clock_hz × width_bits × transfers_per_cycle`

`payload_bits_per_second = raw_bits_per_second × payload_efficiency`

`payload_bytes_per_second = payload_bits_per_second / 8`

Inputs use Hz, bits and transfers/cycle. Efficiency is a dimensionless factor in (0, 1]. If the supplied clock/rate already excludes idle cycles or overhead, do not subtract it again.

## 2. Serial multi-lane link rate

`raw_bits_per_second = lane_rate_bps × lane_count`

`payload_bits_per_second = raw_bits_per_second × encoding_efficiency × protocol_efficiency`

The lane rate must be consistently defined as raw line bit rate per lane. Encoding and protocol efficiencies are independent factors. The function does not infer a PHY encoding, FEC overhead, packet size, replay rate or real workload utilization.

## 3. Addressable capacity

For an N-bit address field and an addressable unit of U bytes:

`theoretical_capacity_bytes = 2^N × U`

This is a theoretical upper bound, not a statement about implemented memory. Address decode, reserved ranges, aliases, translation, protection, device population and architectural constraints may reduce usable capacity.

## 4. DC power-path first-order estimate

`voltage_drop_v = load_current_a × loop_resistance_ohm`

`load_voltage_v = source_voltage_v − voltage_drop_v`

`conductor_dissipation_w = load_current_a² × loop_resistance_ohm`

Use complete outgoing-plus-return loop resistance, including connectors and interconnects. Resistance varies with temperature and contact condition. This model excludes inductance, distributed impedance, regulator response, current sharing and transient behavior.

## 5. Capacitor transient droop estimate

`capacitive_droop_v = current_step_a × duration_s / capacitance_f`

`esr_step_v = current_step_a × esr_ohm`

`total_first_order_droop_v = capacitive_droop_v + esr_step_v`

This is a first-order lumped approximation. It excludes ESL, distributed PDN impedance, regulator loop response, bias derating, temperature, tolerance and layout parasitics.

## 6. API contract

All calculator inputs use SI units. Invalid, non-finite, negative where prohibited, or boolean-as-number inputs raise `ValueError`. Returned estimates are immutable dataclasses. The functions have no I/O, network, filesystem, hardware-control or device-actuation behavior.

## 7. Verification

Run the focused tests:

```bash
python -m unittest discover -s tests -p 'test_bus_*.py' -v
```

The repository's full validation workflow additionally runs the full unit suite, schema and documentation validators, graph/integrity audits and other domain gates.

## 8. Engineering boundary

These functions support early estimates and education only. They are not substitutes for:
- protocol-specific traffic analysis and measured workload characterization;
- timing closure, CDC/RDC analysis, signal-integrity and power-integrity simulation;
- exact component datasheets, cable/connector specifications and standards;
- thermal, tolerance, worst-case and fault analysis;
- calibrated bench measurements and independent design review.

No calculator result can set a physical test to PASS or establish product compliance.
