import math
import unittest

from ekta_runtime.units import (
    DIMENSIONLESS, LENGTH, TIME, Quantity, Unit, UNITS, degrees, metres,
)


class UnitTests(unittest.TestCase):
    def test_metric_length_conversion_is_explicit(self):
        value = Quantity(1500.0, UNITS["mm"])
        self.assertAlmostEqual(value.to(UNITS["m"]).value, 1.5)

    def test_incompatible_dimensions_cannot_be_converted_or_added(self):
        distance = Quantity(2.0, metres)
        duration = Quantity(3.0, UNITS["s"])
        with self.assertRaises(ValueError):
            distance.to(UNITS["s"])
        with self.assertRaises(ValueError):
            _ = distance + duration

    def test_quantity_multiplication_and_division_compose_dimensions(self):
        speed = Quantity(10.0, metres) / Quantity(2.0, UNITS["s"])
        self.assertEqual(speed.dimension, LENGTH / TIME)
        self.assertAlmostEqual(speed.value, 5.0)

    def test_angle_conversion_uses_radians_as_base(self):
        angle = Quantity(180.0, degrees)
        self.assertAlmostEqual(angle.to(UNITS["rad"]).value, math.pi)

    def test_non_finite_quantity_is_rejected(self):
        with self.assertRaises(ValueError):
            Quantity(float("nan"), metres)

    def test_unit_scale_must_be_positive_and_finite(self):
        with self.assertRaises(ValueError):
            Unit("bad", LENGTH, 0.0)


if __name__ == "__main__":
    unittest.main()
