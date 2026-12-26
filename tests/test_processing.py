import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from ekta_runtime.processing import (
    ProcessingEngineError,
    ProcessingEngineRegistry,
    plan_pipeline,
)


class ProcessingEngineRegistryTests(unittest.TestCase):
    def test_registry_loads_unique_engine_contracts(self):
        registry = ProcessingEngineRegistry(ROOT)
        engines = registry.list_engines()
        engine_ids = [item["engine_id"] for item in engines]
        self.assertGreaterEqual(len(engines), 12)
        self.assertEqual(len(engine_ids), len(set(engine_ids)))
        self.assertIsNotNone(registry.get_engine("EKTA-ENG-INGEST"))

    def test_uapge_web_engine_is_declared_as_partial_scaffold_only(self):
        registry = ProcessingEngineRegistry(ROOT)
        engine = registry.get_engine("EKTA-ENG-UAPGE-WEB")
        self.assertEqual(engine["maturity"], "PARTIAL")
        self.assertEqual(engine["implementation"]["status"], "PARTIAL")
        self.assertIn("runtime/ekta_runtime/uapge.py", engine["implementation"]["modules"])
        self.assertIn("static_web_scaffold", engine["outputs"])

    def test_uapge_website_context_engine_is_read_only_and_partial(self):
        registry = ProcessingEngineRegistry(ROOT)
        engine = registry.get_engine("EKTA-ENG-WEB-CONTEXT")
        self.assertEqual(engine["maturity"], "PARTIAL")
        self.assertEqual(engine["implementation"]["status"], "PARTIAL")
        self.assertIn("runtime/ekta_runtime/website_context.py", engine["implementation"]["modules"])
        self.assertIn("website_context_manifest", engine["outputs"])
        self.assertIn("filesystem.read", engine["permissions"])



    def test_unknown_engine_is_rejected(self):
        registry = ProcessingEngineRegistry(ROOT)
        with self.assertRaises(ProcessingEngineError):
            registry.get_engine("EKTA-ENG-DOES-NOT-EXIST")

    def test_domain_filter_returns_only_matching_engines(self):
        registry = ProcessingEngineRegistry(ROOT)
        engines = registry.list_engines(domain="knowledge")
        self.assertTrue(engines)
        self.assertTrue(all("knowledge" in item["domains"] for item in engines))

    def test_pipeline_plan_is_deterministic_and_dependency_ordered(self):
        workflow = {
            "pipeline_id": "test-ingestion",
            "steps": [
                {"step_id": "index", "engine_id": "EKTA-ENG-INDEX", "depends_on": ["normalize"]},
                {"step_id": "normalize", "engine_id": "EKTA-ENG-NORMALIZE", "depends_on": ["capture"]},
                {"step_id": "capture", "engine_id": "EKTA-ENG-INGEST", "depends_on": []},
            ],
        }
        first = plan_pipeline(workflow)
        second = plan_pipeline(workflow)
        self.assertEqual(first, second)
        self.assertEqual([step["step_id"] for step in first["steps"]], ["capture", "normalize", "index"])
        self.assertEqual(first["execution_mode"], "plan_only")
        self.assertFalse(first["execution_authorized"])

    def test_pipeline_cycle_is_rejected(self):
        workflow = {
            "pipeline_id": "cyclic",
            "steps": [
                {"step_id": "a", "engine_id": "EKTA-ENG-INGEST", "depends_on": ["b"]},
                {"step_id": "b", "engine_id": "EKTA-ENG-INDEX", "depends_on": ["a"]},
            ],
        }
        with self.assertRaises(ProcessingEngineError):
            plan_pipeline(workflow)

    def test_unknown_dependency_is_rejected(self):
        workflow = {
            "pipeline_id": "broken",
            "steps": [
                {"step_id": "a", "engine_id": "EKTA-ENG-INGEST", "depends_on": ["missing"]},
            ],
        }
        with self.assertRaises(ProcessingEngineError):
            plan_pipeline(workflow)

    def test_unregistered_engine_in_pipeline_is_rejected(self):
        workflow = {
            "pipeline_id": "unregistered",
            "steps": [
                {"step_id": "a", "engine_id": "EKTA-ENG-UNTRUSTED", "depends_on": []},
            ],
        }
        with self.assertRaises(ProcessingEngineError):
            plan_pipeline(workflow)


if __name__ == "__main__":
    unittest.main()
