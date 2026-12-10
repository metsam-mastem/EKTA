import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from fastapi.testclient import TestClient
from ekta_runtime.api import app
from ekta_runtime.embedded import EmbeddedWorkbench
sys.path.insert(0, str(ROOT / "tools"))
from validate_frontend import validate_frontend


class EmbeddedWorkbenchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workbench = EmbeddedWorkbench(ROOT)
        cls.client = TestClient(app)

    def test_catalogs_load_and_have_stable_unique_ids(self):
        self.assertEqual(len(self.workbench.list_boards()), 2)
        self.assertEqual(len(self.workbench.list_experiments()), 20)
        self.assertEqual(len({item["experiment_id"] for item in self.workbench.list_experiments()}), 20)

    def test_esp32_input_only_pins_are_not_outputs(self):
        with self.assertRaisesRegex(ValueError, "not a digital output"):
            self.workbench.simulate_gpio_output("esp32-devkit-v1-wroom32", "GPIO34", 1)

    def test_board_profiles_retain_source_provenance(self):
        esp = self.workbench.get_board("esp32-devkit-v1-wroom32")
        avr = self.workbench.get_board("atmega8a-dip28-reference")
        self.assertIn("HES-SRC-027", esp["source_ids"])
        self.assertIn("HES-SRC-030", avr["source_ids"])

    def test_atmega8a_dip28_pin_numbers_match_datasheet(self):
        board = self.workbench.get_board("atmega8a-dip28-reference")
        pins = {item["name"]: item.get("number") for item in board["pins"]}
        self.assertEqual(pins["PD6/AIN0"], 12)
        self.assertEqual(pins["PD7/AIN1"], 13)
        self.assertEqual(pins["PB0/ICP1"], 14)
        self.assertEqual(pins["PB5/SCK"], 19)

    def test_strapping_pin_warning_and_safe_default(self):
        result = self.workbench.simulate_gpio_output("esp32-devkit-v1-wroom32", "GPIO2", 1)
        self.assertTrue(any("Strapping pin" in warning for warning in result["warnings"]))
        page = (ROOT / "runtime" / "web" / "embedded.html").read_text(encoding="utf-8")
        self.assertIn('const preferred=outs.find(p=>p.name==="GPIO18")', page)

    def test_gpio_behavioral_demo_is_explicitly_non_physical(self):
        result = self.workbench.simulate_gpio_output("esp32-devkit-v1-wroom32", "GPIO18", 1)
        self.assertEqual(result["modeled_voltage_v"], 3.3)
        self.assertFalse(result["physical_hardware_accessed"])
        self.assertEqual(result["execution_mode"], "BEHAVIORAL_DEMO")

    def test_api_exposes_board_and_experiment_catalogs(self):
        overview = self.client.get("/api/v1/hes/embedded/overview")
        self.assertEqual(overview.status_code, 200)
        self.assertEqual(overview.json()["experiment_count"], 20)
        self.assertFalse(overview.json()["simulation"]["physical_io_enabled"])
        self.assertEqual(self.client.get("/api/v1/hes/embedded/boards").json()["count"], 2)
        self.assertEqual(self.client.get("/api/v1/hes/embedded/experiments").json()["count"], 20)

    def test_api_rejects_input_only_gpio_and_unknown_records(self):
        bad_pin = self.client.post("/api/v1/hes/embedded/simulate/gpio", json={
            "board_id": "esp32-devkit-v1-wroom32", "pin": "GPIO34", "value": 1
        })
        self.assertEqual(bad_pin.status_code, 400)
        self.assertEqual(self.client.get("/api/v1/hes/embedded/boards/not-a-board").status_code, 404)
        self.assertEqual(self.client.get("/api/v1/hes/embedded/experiments/not-a-lab").status_code, 404)

    def test_embedded_frontend_has_valid_rtl_and_javascript(self):
        errors = validate_frontend(ROOT / "runtime" / "web" / "embedded.html", require_node=False, required_ids={"maturity", "summary", "board-select", "pin-filter", "pin-list", "gpio-pin", "gpio-simulate", "gpio-low", "gpio-result", "lab-filter", "lab-list", "lab-detail"})
        self.assertEqual(errors, [])

    def test_embedded_workbench_page_is_served(self):
        response = self.client.get("/embedded")
        self.assertEqual(response.status_code, 200)
        self.assertIn("HES Embedded Workbench", response.text)
        self.assertIn("gpio-simulate", response.text)


if __name__ == "__main__":
    unittest.main()
