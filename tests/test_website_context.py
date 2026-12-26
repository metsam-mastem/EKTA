from __future__ import annotations

import contextlib
import io
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from ekta_runtime.uapge import main
from ekta_runtime.website_context import resolve_website_context


ROOT = Path(__file__).resolve().parents[1]
BRIEF_PATH = ROOT / "docs" / "UAPGE" / "examples" / "sheed-powerhub-brief.json"


class WebsiteAtlasContextTests(unittest.TestCase):
    def setUp(self):
        self.brief = json.loads(BRIEF_PATH.read_text(encoding="utf-8"))

    def test_hardware_website_resolves_baseline_and_domain_atlases(self):
        context = resolve_website_context(self.brief, ROOT)
        selected = set(context["selected_atlas_ids"])
        expected = {
            "EKTA-ATL-000001",
            "EKTA-ATL-000002",
            "EKTA-ATL-000009",
            "EKTA-ATL-000011",
            "EKTA-ATL-000018",
            "EKTA-ATL-000022",
            "EKTA-ATL-000004",
            "EKTA-ATL-000005",
            "EKTA-ATL-000019",
            "EKTA-ATL-000029",
        }
        self.assertTrue(expected.issubset(selected))
        self.assertNotIn("EKTA-ATL-000007", selected)
        self.assertNotIn("EKTA-ATL-000008", selected)
        self.assertTrue(context["read_only"])
        self.assertEqual(context["unresolved_tags"], [])

    def test_context_manifest_has_revision_and_existing_source_paths(self):
        context = resolve_website_context(self.brief, ROOT)
        self.assertEqual(context["registry_version"], "0.2.0")
        self.assertEqual(context["relations_version"], "0.2.0")
        for atlas in context["atlases"]:
            self.assertTrue((ROOT / atlas["entry_document"]).is_file())

    def test_context_resolution_is_deterministic(self):
        first = resolve_website_context(self.brief, ROOT)
        second = resolve_website_context(self.brief, ROOT)
        self.assertEqual(first, second)

    def test_free_text_matching_uses_exact_tag_boundaries(self):
        brief = dict(self.brief)
        brief.pop("topic_tags", None)
        brief["name"] = "Email capture landing page"
        brief["description"] = "A simple email signup website."
        brief["features"] = ["email form"]
        context = resolve_website_context(brief, ROOT)
        self.assertNotIn("EKTA-ATL-000013", context["selected_atlas_ids"])

    def test_requested_atlas_records_are_excluded(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_root = Path(temp_dir)
            (temp_root / "registry").mkdir()
            shutil.copy(ROOT / "registry" / "atlases.json", temp_root / "registry" / "atlases.json")
            shutil.copy(ROOT / "registry" / "relations.json", temp_root / "registry" / "relations.json")
            registry_path = temp_root / "registry" / "atlases.json"
            registry = json.loads(registry_path.read_text(encoding="utf-8"))
            target = next(item for item in registry["entries"] if item["atlas_id"] == "EKTA-ATL-000029")
            target["status"] = "REQUESTED"
            registry_path.write_text(json.dumps(registry), encoding="utf-8")
            # Resolver requires canonical entry paths; mirror only the selected entry documents.
            for item in registry["entries"]:
                source = ROOT / item["entry_document"]
                if source.is_file():
                    destination = temp_root / item["entry_document"]
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy(source, destination)
            context = resolve_website_context(self.brief, temp_root)
            self.assertNotIn("EKTA-ATL-000029", context["selected_atlas_ids"])

    def test_context_command_outputs_read_only_manifest(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = main(["context", "--brief", str(BRIEF_PATH), "--root", str(ROOT)])
        self.assertEqual(code, 0)
        payload = json.loads(output.getvalue())
        self.assertTrue(payload["read_only"])
        self.assertIn("EKTA-ATL-000029", payload["selected_atlas_ids"])


if __name__ == "__main__":
    unittest.main()
