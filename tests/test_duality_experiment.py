import unittest

from tools.duality_experiment import (
    changed_fraction, generate_grid, perturb, run, symbol_entropy,
    vertical_symmetry_ratio,
)


class DualityExperimentTests(unittest.TestCase):
    def test_generation_is_deterministic(self):
        self.assertEqual(generate_grid(12, 8, 42), generate_grid(12, 8, 42))

    def test_perturbation_is_deterministic_and_bounded(self):
        grid = generate_grid(10, 10, 3)
        changed = perturb(grid, 0.2, 9)
        self.assertEqual(changed, perturb(grid, 0.2, 9))
        self.assertAlmostEqual(changed_fraction(grid, changed), 0.2)

    def test_entropy_bounds_for_binary_grid(self):
        self.assertEqual(symbol_entropy([[0, 0], [0, 0]]), 0.0)
        self.assertAlmostEqual(symbol_entropy([[0, 1], [0, 1]]), 1.0)

    def test_symmetry_ratio(self):
        self.assertEqual(vertical_symmetry_ratio([[0, 1, 1, 0]]), 1.0)
        self.assertEqual(vertical_symmetry_ratio([[0, 0, 1, 1]]), 0.0)

    def test_run_is_schema_shaped_and_repeatable_except_timestamp(self):
        first = run(8, 6, 11, 0.25, "1" * 40)
        second = run(8, 6, 11, 0.25, "1" * 40)
        self.assertEqual(first["observations"], second["observations"])
        self.assertEqual(len(first["input_artifact"]["sha256"]), 64)
        self.assertEqual(first["status"], "RUN")

    def test_invalid_revision_rejected(self):
        with self.assertRaises(ValueError):
            run(8, 6, 11, 0, "not-a-sha")


if __name__ == "__main__":
    unittest.main()
