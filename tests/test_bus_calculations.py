import math
import unittest

from ekta_runtime.bus_calculations import (
    addressable_capacity_bytes,
    capacitor_transient_droop,
    parallel_bus_rate,
    power_path_estimate,
    serial_link_payload_rate,
)


class BusCalculationTests(unittest.TestCase):
    def test_parallel_bus_raw_and_payload_rate(self):
        result = parallel_bus_rate(
            clock_hz=50_000_000, width_bits=32,
            transfers_per_cycle=1, payload_efficiency=0.8,
        )
        self.assertEqual(result.raw_bits_per_second, 1_600_000_000)
        self.assertEqual(result.payload_bits_per_second, 1_280_000_000)
        self.assertEqual(result.payload_bytes_per_second, 160_000_000)

    def test_parallel_bus_supports_multiple_transfers_per_cycle(self):
        result = parallel_bus_rate(
            clock_hz=100_000_000, width_bits=16,
            transfers_per_cycle=2, payload_efficiency=1.0,
        )
        self.assertEqual(result.raw_bits_per_second, 3_200_000_000)

    def test_serial_link_aggregates_lanes_and_separates_efficiencies(self):
        result = serial_link_payload_rate(
            lane_rate_bps=10_000_000_000, lane_count=4,
            encoding_efficiency=128 / 130, protocol_efficiency=0.9,
        )
        self.assertAlmostEqual(result.raw_bits_per_second, 40_000_000_000)
        self.assertAlmostEqual(
            result.payload_bits_per_second,
            40_000_000_000 * (128 / 130) * 0.9,
        )

    def test_addressable_capacity_is_byte_granularity_aware(self):
        self.assertEqual(addressable_capacity_bytes(address_bits=16), 65_536)
        self.assertEqual(addressable_capacity_bytes(address_bits=16, address_unit_bytes=4), 262_144)

    def test_power_path_estimate_includes_loop_resistance(self):
        result = power_path_estimate(
            source_voltage_v=12.0, load_current_a=2.0, loop_resistance_ohm=0.15,
        )
        self.assertAlmostEqual(result.voltage_drop_v, 0.3)
        self.assertAlmostEqual(result.load_voltage_v, 11.7)
        self.assertAlmostEqual(result.conductor_dissipation_w, 0.6)

    def test_power_path_rejects_negative_load_voltage(self):
        with self.assertRaises(ValueError):
            power_path_estimate(
                source_voltage_v=5.0, load_current_a=10.0, loop_resistance_ohm=1.0,
            )

    def test_capacitor_transient_droop_includes_esr_step(self):
        result = capacitor_transient_droop(
            current_step_a=2.0, duration_s=1e-3,
            capacitance_f=1000e-6, esr_ohm=0.02,
        )
        self.assertAlmostEqual(result.capacitive_droop_v, 2.0)
        self.assertAlmostEqual(result.esr_step_v, 0.04)
        self.assertAlmostEqual(result.total_first_order_droop_v, 2.04)

    def test_invalid_non_finite_or_out_of_range_values_are_rejected(self):
        with self.assertRaises(ValueError):
            parallel_bus_rate(clock_hz=float("nan"), width_bits=8)
        with self.assertRaises(ValueError):
            serial_link_payload_rate(lane_rate_bps=1e9, lane_count=0)
        with self.assertRaises(ValueError):
            addressable_capacity_bytes(address_bits=0)
        with self.assertRaises(ValueError):
            power_path_estimate(source_voltage_v=5, load_current_a=-1, loop_resistance_ohm=0.1)
        with self.assertRaises(ValueError):
            capacitor_transient_droop(current_step_a=1, duration_s=1e-3, capacitance_f=0)

    def test_boolean_is_not_accepted_as_numeric_input(self):
        with self.assertRaises(ValueError):
            parallel_bus_rate(clock_hz=True, width_bits=8)


if __name__ == "__main__":
    unittest.main()
