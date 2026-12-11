"""First-order bus-throughput and power-distribution estimates.

These functions are educational engineering aids. They do not model protocol
state machines, SI/PI parasitics, regulator dynamics, temperature dependence,
cable standards, protection behavior, or hardware compliance.
"""
from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True, slots=True)
class BusRateEstimate:
    raw_bits_per_second: float
    payload_bits_per_second: float
    payload_bytes_per_second: float


@dataclass(frozen=True, slots=True)
class PowerPathEstimate:
    voltage_drop_v: float
    load_voltage_v: float
    conductor_dissipation_w: float


@dataclass(frozen=True, slots=True)
class CapacitorDroopEstimate:
    capacitive_droop_v: float
    esr_step_v: float
    total_first_order_droop_v: float


def _finite_number(name: str, value: float, *, minimum: float, strict: bool = False) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite number")
    numeric = float(value)
    if not math.isfinite(numeric):
        raise ValueError(f"{name} must be a finite number")
    if numeric < minimum or (strict and numeric == minimum):
        relation = "greater than" if strict else "at least"
        raise ValueError(f"{name} must be {relation} {minimum}")
    return numeric


def _positive_integer(name: str, value: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError(f"{name} must be a positive integer")
    return value


def _efficiency(name: str, value: float) -> float:
    result = _finite_number(name, value, minimum=0.0, strict=True)
    if result > 1.0:
        raise ValueError(f"{name} must not exceed 1")
    return result


def parallel_bus_rate(
    *,
    clock_hz: float,
    width_bits: int,
    transfers_per_cycle: float = 1.0,
    payload_efficiency: float = 1.0,
) -> BusRateEstimate:
    """Estimate a parallel bus rate from clock, width and transfer cadence.

    Raw rate = clock × bits/transfer × transfers/cycle. Payload efficiency
    is an explicit aggregate factor for idle cycles, protocol overhead and
    other losses; do not apply the same overhead twice.
    """
    clock = _finite_number("clock_hz", clock_hz, minimum=0.0, strict=True)
    width = _positive_integer("width_bits", width_bits)
    transfers = _finite_number("transfers_per_cycle", transfers_per_cycle, minimum=0.0, strict=True)
    efficiency = _efficiency("payload_efficiency", payload_efficiency)
    raw = clock * width * transfers
    payload = raw * efficiency
    if not math.isfinite(raw) or not math.isfinite(payload):
        raise ValueError("calculation produced a non-finite result")
    return BusRateEstimate(raw, payload, payload / 8.0)


def serial_link_payload_rate(
    *,
    lane_rate_bps: float,
    lane_count: int,
    encoding_efficiency: float = 1.0,
    protocol_efficiency: float = 1.0,
) -> BusRateEstimate:
    """Estimate aggregate payload rate across serial lanes.

    Lane rate must be consistently defined as raw line bit rate per lane.
    Encoding and protocol efficiencies are independent multiplicative
    factors; use 1.0 when an efficiency is already included in a supplied
    rate to avoid double-counting.
    """
    lane_rate = _finite_number("lane_rate_bps", lane_rate_bps, minimum=0.0, strict=True)
    lanes = _positive_integer("lane_count", lane_count)
    encoding = _efficiency("encoding_efficiency", encoding_efficiency)
    protocol = _efficiency("protocol_efficiency", protocol_efficiency)
    raw = lane_rate * lanes
    payload = raw * encoding * protocol
    if not math.isfinite(raw) or not math.isfinite(payload):
        raise ValueError("calculation produced a non-finite result")
    return BusRateEstimate(raw, payload, payload / 8.0)


def addressable_capacity_bytes(*, address_bits: int, address_unit_bytes: int = 1) -> int:
    """Return theoretical capacity for an N-bit address and addressable unit.

    This is an upper bound only; implemented decode, reserved regions,
    translation, device population and architecture constraints may reduce it.
    """
    bits = _positive_integer("address_bits", address_bits)
    unit = _positive_integer("address_unit_bytes", address_unit_bytes)
    return (1 << bits) * unit


def power_path_estimate(
    *,
    source_voltage_v: float,
    load_current_a: float,
    loop_resistance_ohm: float,
) -> PowerPathEstimate:
    """Estimate DC drop and I²R loss using complete loop resistance."""
    voltage = _finite_number("source_voltage_v", source_voltage_v, minimum=0.0, strict=True)
    current = _finite_number("load_current_a", load_current_a, minimum=0.0)
    resistance = _finite_number("loop_resistance_ohm", loop_resistance_ohm, minimum=0.0)
    drop = current * resistance
    load_voltage = voltage - drop
    if load_voltage < 0.0:
        raise ValueError("estimated voltage drop exceeds source voltage")
    dissipation = current * current * resistance
    if not all(math.isfinite(x) for x in (drop, load_voltage, dissipation)):
        raise ValueError("calculation produced a non-finite result")
    return PowerPathEstimate(drop, load_voltage, dissipation)


def capacitor_transient_droop(
    *,
    current_step_a: float,
    duration_s: float,
    capacitance_f: float,
    esr_ohm: float = 0.0,
) -> CapacitorDroopEstimate:
    """Estimate capacitor droop as ΔI·Δt/C plus the instantaneous ESR step.

    ESL, distributed PDN impedance, regulator response, bias derating,
    temperature and capacitor tolerance are intentionally excluded.
    """
    current = _finite_number("current_step_a", current_step_a, minimum=0.0)
    duration = _finite_number("duration_s", duration_s, minimum=0.0, strict=True)
    capacitance = _finite_number("capacitance_f", capacitance_f, minimum=0.0, strict=True)
    esr = _finite_number("esr_ohm", esr_ohm, minimum=0.0)
    capacitive = current * duration / capacitance
    esr_step = current * esr
    total = capacitive + esr_step
    if not all(math.isfinite(x) for x in (capacitive, esr_step, total)):
        raise ValueError("calculation produced a non-finite result")
    return CapacitorDroopEstimate(capacitive, esr_step, total)
