from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class UniversalWorkbenchIntegrationTests(unittest.TestCase):
    def test_integration_contract_links_existing_owners(self):
        contract = (ROOT / "docs/UNIVERSAL_WORKBENCH/MEMORY_AND_CREATIVE_INTEGRATION.md").read_text(encoding="utf-8")
        required = (
            "Universal Canonical Memory",
            "Knowledge Intelligence",
            "Plugin Orchestration",
            "EKTA Studio",
            "Media & Motion Foundry",
            "JARYAN Creative Studio",
            "Model Gateway",
        )
        for owner in required:
            with self.subTest(owner=owner):
                self.assertIn(owner, contract)

    def test_canonical_owner_files_exist(self):
        paths = (
            "docs/UCM/ARCHITECTURE.md",
            "docs/KNOWLEDGE_INTELLIGENCE",
            "docs/UNIVERSAL_WORKBENCH/README.md",
            "docs/MEDIA_MOTION_FOUNDRY/README.md",
            "projects/jaryan-creative-studio/README.md",
            "runtime/ekta_runtime/workspace.py",
            "tools/media_foundry.py",
        )
        for relative in paths:
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).exists(), relative)

    def test_integration_does_not_add_parallel_memory_or_plugin_registry(self):
        contract = (ROOT / "docs/UNIVERSAL_WORKBENCH/MEMORY_AND_CREATIVE_INTEGRATION.md").read_text(encoding="utf-8")
        self.assertIn("does not introduce another workbench runtime, memory store", contract)
        self.assertIn("Plugin Orchestration", contract)
        self.assertIn("UCM remains the canonical memory envelope", contract)

    def test_uwia_navigation_exposes_integration_contract(self):
        readme = (ROOT / "docs/UNIVERSAL_WORKBENCH/README.md").read_text(encoding="utf-8")
        self.assertIn("MEMORY_AND_CREATIVE_INTEGRATION.md", readme)
        roadmap = (ROOT / "docs/UNIVERSAL_WORKBENCH/ROADMAP_AND_ACCEPTANCE.md").read_text(encoding="utf-8")
        self.assertIn("Worker maturity policy", roadmap)


if __name__ == "__main__":
    unittest.main()
