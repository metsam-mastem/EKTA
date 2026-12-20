"""Dependency-free smoke tests for the checked-in EPF contracts.
Run: python -m unittest discover -s tests -v
These tests do not compile firmware or validate physical electrical safety.
"""
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]

class EPFContractTests(unittest.TestCase):
    def test_pin_profile_schema_is_valid_json(self):
        schema = json.loads((ROOT / "PIN_PROFILE.schema.json").read_text())
        self.assertEqual(schema["title"], "EKTA EPF Pin Profile")
        self.assertIn("identity_status", schema["properties"])

    def test_rp2040_firmware_has_fixed_allowlist(self):
        source = (ROOT / "firmware/rp2040/main.py").read_text()
        for token in ("RP2040:GP2", "RP2040:GP3", "RP2040:GP26", "RP2040:GP15"):
            self.assertIn(token, source)
        self.assertIn("SYSTEM.SAFE", source)

    def test_host_binds_to_loopback_in_documented_command(self):
        readme = (ROOT / "host/README.md").read_text()
        self.assertIn("127.0.0.1", readme)

    def test_unknown_pin_is_not_auto_discovered(self):
        safety = (ROOT / "SAFETY.md").read_text()
        self.assertIn("Unknown-pin quarantine", safety)
        self.assertIn("Never apply arbitrary", safety)

if __name__ == "__main__":
    unittest.main()
