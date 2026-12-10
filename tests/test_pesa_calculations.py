import math
import unittest

from ekta_runtime.pesa_calculations import buck_ccm_first_order


class PesaBuckCalculationTests(unittest.TestCase):
    def test_ideal_duty_cycle_and_inductor_ripple(self):
        result = buck_ccm_first_order(
            vin_v=12.0, vout_v=5.0, iout_a=2.0,
            switching_frequency_hz=100_000.0, inductance_h=100e-6,
        )
        self.assertAlmostEqual(result.duty_cycle_ideal, 5.0 / 12.0)
        self.assertAlmostEqual(result.inductor_ripple_peak_to_peak_a, 2.9166666667)

    def test_peak_and_rms_inductor_current(self):
        result = buck_ccm_first_order(
            vin_v=12.0, vout_v=5.0, iout_a=2.0,
            switching_frequency_hz=100_000.0, inductance_h=100e-6,
        )
        ripple = result.inductor_ripple_peak_to_peak_a
        self.assertAlmostEqual(result.inductor_peak_current_a, 2.0 + ripple / 2.0)
        self.assertAlmostEqual(result.inductor_rms_current_a, math.sqrt(4.0 + ripple**2 / 12.0))

    def test_conduction_mode_boundary_is_reported(self):
        result = buck_ccm_first_order(
            vin_v=12.0, vout_v=5.0, iout_a=0.1,
            switching_frequency_hz=100_000.0, inductance_h=100e-6,
        )
        self.assertFalse(result.ccm_boundary_satisfied)

    def test_efficiency_changes_input_power_and_loss_not_ideal_duty(self):
        result = buck_ccm_first_order(
            vin_v=12.0, vout_v=5.0, iout_a=2.0,
            switching_frequency_hz=100_000.0, inductance_h=100e-6,
            efficiency=0.9,
        )
        self.assertAlmostEqual(result.output_power_w, 10.0)
        self.assertAlmostEqual(result.input_power_estimate_w, 10.0 / 0.9)
        self.assertAlmostEqual(result.loss_estimate_w, 10.0 / 0.9 - 10.0)
        self.assertAlmostEqual(result.duty_cycle_ideal, 5.0 / 12.0)

    def test_capacitor_ripple_estimate_includes_capacitance_and_esr(self):
        result = buck_ccm_first_order(
            vin_v=12.0, vout_v=5.0, iout_a=2.0,
            switching_frequency_hz=100_000.0, inductance_h=100e-6,
            output_capacitance_f=100e-6, capacitor_esr_ohm=0.02,
        )
        expected = result.inductor_ripple_peak_to_peak_a * (
            0.02 + 1.0 / (8.0 * 100_000.0 * 100e-6)
        )
        self.assertAlmostEqual(result.output_ripple_estimate_v_pp, expected)

    def test_step_down_condition_is_required(self):
        with self.assertRaises(ValueError):
            buck_ccm_first_order(
                vin_v=5.0, vout_v=12.0, iout_a=1.0,
                switching_frequency_hz=100_000.0, inductance_h=100e-6,
            )

    def test_efficiency_must_be_in_open_closed_unit_interval(self):
        for efficiency in (0.0, -0.1, 1.01, float("nan")):
            with self.subTest(efficiency=efficiency), self.assertRaises(ValueError):
                buck_ccm_first_order(
                    vin_v=12.0, vout_v=5.0, iout_a=1.0,
                    switching_frequency_hz=100_000.0, inductance_h=100e-6,
                    efficiency=efficiency,
                )

    def test_non_finite_and_non_positive_inputs_are_rejected(self):
        invalid_cases = (
            {"vin_v": float("inf")},
            {"vout_v": 0.0},
            {"iout_a": -1.0},
            {"switching_frequency_hz": 0.0},
            {"inductance_h": float("nan")},
        )
        base = dict(vin_v=12.0, vout_v=5.0, iout_a=1.0,
                    switching_frequency_hz=100_000.0, inductance_h=100e-6)
        for override in invalid_cases:
            with self.subTest(override=override), self.assertRaises(ValueError):
                buck_ccm_first_order(**(base | override))


if __name__ == "__main__":
    unittest.main()
