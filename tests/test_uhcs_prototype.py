import json
import tempfile
import unittest
from pathlib import Path

from uhcs_prototype import (
    inventory,
    list_workloads,
    run_workload,
    save_run,
    validate_workload,
)


class UHCSSoftwarePrototypeTests(unittest.TestCase):
    def test_workload_catalog_is_allow_listed(self):
        self.assertEqual(
            [item["workload_id"] for item in list_workloads()],
            ["json_transform", "matrix_multiply"],
        )

    def test_unknown_workload_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Unsupported workload"):
            validate_workload("arbitrary_shell", {})

    def test_matrix_workload_enforces_size_bound(self):
        with self.assertRaisesRegex(ValueError, "size"):
            validate_workload("matrix_multiply", {"size": 100000})

    def test_inventory_is_read_only_and_reports_core_host_fields(self):
        result = inventory()
        self.assertEqual(result["resource_type"], "host_cpu")
        self.assertTrue(result["platform"])
        self.assertTrue(result["architecture"])
        self.assertGreaterEqual(result["logical_cpu_count"], 1)
        self.assertTrue(result["python_version"])

    def test_cpu_run_preserves_deterministic_output_digest(self):
        first = run_workload("json_transform", {"records": 20}, repetitions=2, warmups=0)
        second = run_workload("json_transform", {"records": 20}, repetitions=2, warmups=0)
        self.assertEqual(first["output_digest"], second["output_digest"])
        self.assertEqual(first["status"], "PASS")
        self.assertEqual(first["execution_profile"], "cpu")

    def test_reference_profile_is_not_misrepresented_as_simulator_or_hardware_measurement(self):
        result = run_workload(
            "json_transform", {"records": 10}, repetitions=1, warmups=0,
            execution_profile="reference",
        )
        self.assertTrue(result["reference_only"])
        self.assertIn("not a simulator", result["limitations"][0].lower())
        self.assertIn("not target-hardware performance", " ".join(result["limitations"]).lower())

    def test_run_record_contains_reproducibility_and_measurement_fields(self):
        result = run_workload("matrix_multiply", {"size": 4}, repetitions=2, warmups=1)
        self.assertEqual(len(result["repetitions"]), 2)
        self.assertEqual(len(result["input_digest"]), 64)
        self.assertEqual(len(result["output_digest"]), 64)
        self.assertIn("environment", result)
        self.assertIn("configuration_digest", result)
        self.assertIn("wall_time_ns", result["repetitions"][0])

    def test_save_run_refuses_overwrite_by_default(self):
        result = run_workload("json_transform", {"records": 5}, repetitions=1, warmups=0)
        with tempfile.TemporaryDirectory() as tmp:
            first = save_run(result, Path(tmp))
            self.assertTrue(first["json_path"].is_file())
            with self.assertRaisesRegex(FileExistsError, "already exists"):
                save_run(result, Path(tmp))
            parsed = json.loads(first["json_path"].read_text(encoding="utf-8"))
            self.assertEqual(parsed["run_id"], result["run_id"])


if __name__ == "__main__":
    unittest.main()
