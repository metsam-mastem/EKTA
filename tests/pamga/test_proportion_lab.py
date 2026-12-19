import math
import unittest
from tools.pamga.proportion_lab import (
    compare_ratio, fit_rectangle, metallic_ratio, ratio_catalog, root_ratio
)


class ProportionLabTests(unittest.TestCase):
    def test_root_ratio(self):
        self.assertAlmostEqual(root_ratio(2), math.sqrt(2))
        self.assertAlmostEqual(root_ratio(5), math.sqrt(5))

    def test_rejects_non_positive_root_index(self):
        with self.assertRaises(ValueError):
            root_ratio(0)

    def test_metallic_ratios(self):
        self.assertAlmostEqual(metallic_ratio(1), (1 + math.sqrt(5)) / 2)
        self.assertAlmostEqual(metallic_ratio(2), 1 + math.sqrt(2))
        self.assertAlmostEqual(metallic_ratio(3), (3 + math.sqrt(13)) / 2)

    def test_ratio_comparison_uses_signed_target_relative_error(self):
        target = math.sqrt(2)
        result = compare_ratio(600, 400, target)
        self.assertAlmostEqual(result["actual_ratio"], 1.5)
        self.assertAlmostEqual(result["relative_error_percent"], (1.5 - target) / target * 100)

    def test_fit_rectangle_preserves_area_and_target_ratio(self):
        result = fit_rectangle(600, 400, math.sqrt(2), mode="preserve_area")
        self.assertAlmostEqual(result["width"] * result["height"], 240000)
        self.assertAlmostEqual(result["width"] / result["height"], math.sqrt(2))

    def test_fit_rectangle_preserves_width(self):
        result = fit_rectangle(600, 400, 1.5, mode="preserve_width")
        self.assertAlmostEqual(result["width"], 600)
        self.assertAlmostEqual(result["height"], 400)

    def test_fit_rectangle_preserves_height(self):
        result = fit_rectangle(600, 400, 1.5, mode="preserve_height")
        self.assertAlmostEqual(result["height"], 400)
        self.assertAlmostEqual(result["width"], 600)

    def test_rejects_invalid_dimensions(self):
        with self.assertRaises(ValueError):
            compare_ratio(-1, 400, 1.5)

    def test_rejects_non_finite_dimensions(self):
        with self.assertRaises(ValueError):
            compare_ratio(float("nan"), 400, 1.5)

    def test_catalog_is_deterministic_and_has_both_families(self):
        catalog = ratio_catalog(2, 2)
        self.assertEqual(len(catalog), 4)
        self.assertEqual([x["family"] for x in catalog],
                         ["root", "root", "metallic", "metallic"])


if __name__ == "__main__":
    unittest.main()
