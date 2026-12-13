from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from ekta_runtime.uapge import generate_web, validate_brief


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "schemas" / "uapge-app-brief.schema.json"


def brief():
    return {
        "schema_version": "1.0", "project_id": "UAPGE-DEMO-001",
        "name": "Demo App", "app_type": "pwa", "targets": ["web-html", "pwa"],
        "features": ["Offline mode"], "policy": {
            "network_access": False, "execute_generated_code": False,
            "overwrite_existing": False, "signing": "approval-required",
            "install": "approval-required", "publish": "approval-required"
        }
    }


class UAPGEGeneratorTests(unittest.TestCase):
    def test_schema_is_valid(self):
        import jsonschema
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        jsonschema.Draft202012Validator.check_schema(schema)

    def test_valid_human_or_agent_brief_is_accepted(self):
        self.assertEqual(validate_brief(brief()), [])

    def test_network_execution_is_rejected(self):
        data = brief()
        data["policy"]["network_access"] = True
        self.assertTrue(validate_brief(data))

    def test_generates_web_and_pwa_scaffold(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "generated"
            files = generate_web(brief(), output)
            self.assertIn("index.html", files)
            self.assertTrue((output / "manifest.webmanifest").exists())

    def test_refuses_to_overwrite_existing_destination(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "existing"
            output.mkdir()
            with self.assertRaises(FileExistsError):
                generate_web(brief(), output)

    def test_escapes_untrusted_html_content(self):
        data = brief()
        data["name"] = "<script>alert(1)</script>"
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "generated"
            generate_web(data, output)
            html = (output / "index.html").read_text(encoding="utf-8")
            self.assertNotIn("<script>alert(1)</script>", html)


if __name__ == "__main__":
    unittest.main()
