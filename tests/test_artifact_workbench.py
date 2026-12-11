from __future__ import annotations

import re
import shutil
import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AWB = ROOT / "runtime" / "web" / "artifact-workbench"


class ArtifactWorkbenchParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: list[str] = []
        self.sandbox_values: list[str] = []
        self.scripts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if values.get("id"):
            self.ids.append(values["id"] or "")
        if tag == "iframe":
            self.sandbox_values.append(values.get("sandbox", "") or "")
        if tag == "script" and values.get("src"):
            self.scripts.append(values["src"] or "")


class ArtifactWorkbenchTests(unittest.TestCase):
    def test_workbench_entry_is_persian_rtl_and_has_unique_ids(self) -> None:
        source = (AWB / "index.html").read_text(encoding="utf-8")
        parser = ArtifactWorkbenchParser()
        parser.feed(source)
        self.assertIn('<html lang="fa" dir="rtl">', source)
        self.assertEqual(len(parser.ids), len(set(parser.ids)))
        self.assertIn("code-editor", parser.ids)
        self.assertIn("preview-frame", parser.ids)
        self.assertIn("send-to-model", parser.ids)

    def test_preview_iframe_does_not_grant_same_origin_or_top_navigation(self) -> None:
        parser = ArtifactWorkbenchParser()
        parser.feed((AWB / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(parser.sandbox_values, ["allow-scripts"])
        self.assertNotIn("allow-same-origin", parser.sandbox_values[0])
        self.assertNotIn("allow-top-navigation", parser.sandbox_values[0])

    def test_local_model_key_is_not_persisted(self) -> None:
        source = (AWB / "app.js").read_text(encoding="utf-8")
        self.assertIn('localStorage.setItem("ekta-awb-model-config",JSON.stringify({endpoint,model}))', source)
        self.assertNotRegex(source, r'localStorage\.setItem\([^\n]*modelKey')
        self.assertIn('headers.Authorization="Bearer "+modelKey', source)

    def test_project_package_round_trip_and_size_limits_are_present(self) -> None:
        source = (AWB / "app.js").read_text(encoding="utf-8")
        self.assertIn('"format":"ekta-artifact-project"', source)
        self.assertIn('pack.format==="ekta-artifact-project"', source)
        self.assertIn("MAX_FILE=5*1024*1024", source)
        self.assertIn("MAX_TOTAL=25*1024*1024", source)
        self.assertIn('p!==".."', source)

    def test_service_worker_caches_only_the_static_app_shell(self) -> None:
        source = (AWB / "sw.js").read_text(encoding="utf-8")
        self.assertIn('"./index.html"', source)
        self.assertIn('"./app.js"', source)
        self.assertIn('request.method!=="GET"', source)
        self.assertIn("self.skipWaiting()", source)

    @unittest.skipUnless(shutil.which("node"), "Node.js is unavailable")
    def test_application_javascript_parses(self) -> None:
        result = subprocess.run(
            ["node", "--check", str(AWB / "app.js")],
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr or result.stdout)


if __name__ == "__main__":
    unittest.main()
