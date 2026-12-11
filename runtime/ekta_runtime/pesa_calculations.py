"""First-order, idealized power-stage calculations for PESA.

These functions are educational sizing aids, not a substitute for controller
datasheets, non-ideal models, worst-case analysis, simulation, or verification.
"""
from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True, slots=True)
class BuckCCMEstimate:
    """First-order continuous-conduction buck estimates in SI units."""

    duty_cycle_ideal: float
    output_power_w: float
    input_power_estimate_w: float
    loss_estimate_w: float
    inductor_ripple_peak_to_peak_a: float
    inductor_peak_current_a: float
    inductor_valley_current_a: float
    inductor_rms_current_a: float
    ccm_boundary_satisfied: bool
    output_ripple_estimate_v_pp: float | None


def _positive_finite(name: str, value: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite number")
    numeric = float(value)
    if not math.isfinite(numeric) or numeric <= 0.0:
        raise ValueError(f"{name} must be positive and finite")
    return numeric


def buck_ccm_first_order(
    *,
    vin_v: float,
    vout_v: float,
    iout_a: float,
    switching_frequency_hz: float,
    inductance_h: float,
    efficiency: float = 1.0,
    output_capacitance_f: float | None = None,
    capacitor_esr_ohm: float = 0.0,
) -> BuckCCMEstimate:
    """Estimate an asynchronous/synchronous buck stage at one operating point.

    Assumptions: ideal switch/rectifier voltage drops for duty and ripple,
    fixed switching frequency, triangular inductor ripple, and CCM ripple
    expressions. The efficiency parameter is used only for power/loss
    estimation; it does not alter the ideal volt-second duty-cycle equation.
    """
    vin = _positive_finite("vin_v", vin_v)
    vout = _positive_finite("vout_v", vout_v)
    iout = _positive_finite("iout_a", iout_a)
    frequency = _positive_finite("switching_frequency_hz", switching_frequency_hz)
    inductance = _positive_finite("inductance_h", inductance_h)

    eta = _positive_finite("efficiency", efficiency)
    if eta > 1.0:
        raise ValueError("efficiency must be greater than 0 and at most 1")
    if vin <= vout:
        raise ValueError("buck stage requires vin_v greater than vout_v")

    duty = vout / vin
    ripple = ((vin - vout) * duty) / (frequency * inductance)
    output_power = vout * iout
    input_power = output_power / eta
    peak = iout + ripple / 2.0
    valley = iout - ripple / 2.0
    rms = math.sqrt(iout**2 + ripple**2 / 12.0)

    ripple_voltage = None
    if output_capacitance_f is not None:
        capacitance = _positive_finite("output_capacitance_f", output_capacitance_f)
        if isinstance(capacitor_esr_ohm, bool) or not isinstance(capacitor_esr_ohm, (int, float)):
            raise ValueError("capacitor_esr_ohm must be a finite non-negative number")
        esr = float(capacitor_esr_ohm)
        if not math.isfinite(esr) or esr < 0.0:
            raise ValueError("capacitor_esr_ohm must be a finite non-negative number")
        ripple_voltage = ripple * (esr + 1.0 / (8.0 * frequency * capacitance))
    elif capacitor_esr_ohm != 0.0:
        raise ValueError("output_capacitance_f is required when ESR is specified")

    values = (duty, output_power, input_power, ripple, peak, valley, rms)
    if not all(math.isfinite(value) for value in values):
        raise ValueError("calculation produced a non-finite result")
    if ripple_voltage is not None and not math.isfinite(ripple_voltage):
        raise ValueError("ripple estimate produced a non-finite result")

    return BuckCCMEstimate(
        duty_cycle_ideal=duty,
        output_power_w=output_power,
        input_power_estimate_w=input_power,
        loss_estimate_w=input_power - output_power,
        inductor_ripple_peak_to_peak_a=ripple,
        inductor_peak_current_a=peak,
        inductor_valley_current_a=valley,
        inductor_rms_current_a=rms,
        ccm_boundary_satisfied=valley > 0.0,
        output_ripple_estimate_v_pp=ripple_voltage,
    )
