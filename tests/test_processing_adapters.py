import hashlib
import json
import sys
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from ekta_runtime.processing import ProcessingEngineRegistry
from ekta_runtime.processing_adapters import (
    ProcessingAdapterError, ProcessingAdapterRegistry,
    TextNormalizationAdapter, ProvenanceHashAdapter,
)


class ProcessingAdapterTests(unittest.TestCase):
    def setUp(self):
        self.registry = ProcessingAdapterRegistry(ProcessingEngineRegistry(ROOT))

    def test_normalization_adapter_and_envelope(self):
        result = self.registry.run(
            "EKTA-ENG-NORMALIZE", {"text": "  كِتاب   ي عربي  "},
            source_ref="test:normalization", run_id="test-run-001",
        ).to_dict()
        self.assertEqual(result["output"]["normalized_text"], "کتاب ی عربی")
        self.assertFalse(result["side_effects"])
        self.assertEqual(result["provenance"]["input_sha256"], result["input_sha256"])
        self.assertEqual(result["provenance"]["output_sha256"], result["output_sha256"])

    def test_provenance_hashes_exact_utf8_bytes(self):
        result = self.registry.run(
            "EKTA-ENG-PROVENANCE", {"content": "EKTA"},
            source_ref="fixture:ekta", run_id="test-run-002",
        )
        self.assertEqual(result.output["content_sha256"], hashlib.sha256(b"EKTA").hexdigest())
        self.assertEqual(result.output["byte_length"], 4)

    def test_unregistered_adapter_fails_closed(self):
        with self.assertRaises(ProcessingAdapterError):
            self.registry.run("EKTA-ENG-VISION", {"image": "not-a-path"})

    def test_invalid_payload_fails_closed(self):
        with self.assertRaises(ProcessingAdapterError):
            self.registry.run("EKTA-ENG-NORMALIZE", {"text": 42})

    def test_result_envelope_matches_schema(self):
        result = self.registry.run(
            "EKTA-ENG-NORMALIZE", {"text": "EKTA"}, run_id="test-run-003"
        ).to_dict()
        schema = json.loads((ROOT / "schemas" / "processing-result.schema.json").read_text())
        validator = Draft202012Validator(
            schema, format_checker=Draft202012Validator.FORMAT_CHECKER
        )
        self.assertEqual(list(validator.iter_errors(result)), [])

    def test_duplicate_adapter_ids_are_rejected(self):
        with self.assertRaises(ProcessingAdapterError):
            ProcessingAdapterRegistry(
                ProcessingEngineRegistry(ROOT),
                adapters=(TextNormalizationAdapter(), TextNormalizationAdapter()),
            )

    def test_unimplemented_engine_cannot_be_registered(self):
        adapter = type("Unimplemented", (), {
            "engine_id": "EKTA-ENG-VISION", "version": "0.1.0", "side_effects": True,
            "process": lambda self, payload: {},
        })()
        with self.assertRaises(ProcessingAdapterError):
            ProcessingAdapterRegistry(ProcessingEngineRegistry(ROOT), adapters=(adapter,))


    def test_custom_adapter_side_effects_are_reported_from_adapter_contract(self):
        class SideEffectAdapter:
            engine_id = "EKTA-ENG-NORMALIZE"
            version = "0.1.0"
            side_effects = True

            def process(self, payload):
                return {"written": True}

        registry = ProcessingAdapterRegistry(
            ProcessingEngineRegistry(ROOT), adapters=(SideEffectAdapter(),)
        )
        result = registry.run("EKTA-ENG-NORMALIZE", {"text": "x"})
        envelope = result.to_dict()
        self.assertTrue(envelope["side_effects"])
        schema = json.loads((ROOT / "schemas" / "processing-result.schema.json").read_text())
        validator = Draft202012Validator(
            schema, format_checker=Draft202012Validator.FORMAT_CHECKER
        )
        self.assertEqual(list(validator.iter_errors(envelope)), [])

    def test_result_output_is_detached_from_digest_source(self):
        result = self.registry.run("EKTA-ENG-NORMALIZE", {"text": "EKTA"})
        detached = result.output
        detached["normalized_text"] = "tampered"
        serialized = result.to_dict()
        self.assertEqual(serialized["output"]["normalized_text"], "ekta")
        canonical = json.dumps(
            serialized["output"], ensure_ascii=False, sort_keys=True,
            separators=(",", ":"), allow_nan=False,
        ).encode("utf-8")
        self.assertEqual(serialized["output_sha256"], hashlib.sha256(canonical).hexdigest())

    def test_adapter_version_must_match_canonical_declaration(self):
        class MismatchedAdapter:
            engine_id = "EKTA-ENG-NORMALIZE"
            version = "9.9.9"
            side_effects = False

            def process(self, payload):
                return {"normalized_text": "x"}

        with self.assertRaises(ProcessingAdapterError):
            ProcessingAdapterRegistry(
                ProcessingEngineRegistry(ROOT), adapters=(MismatchedAdapter(),)
            )

    def test_invalid_engine_id_and_source_ref_fail_at_boundary(self):
        with self.assertRaises(ProcessingAdapterError):
            self.registry.run([], {"text": "EKTA"})
        with self.assertRaises(ProcessingAdapterError):
            self.registry.run("EKTA-ENG-NORMALIZE", {"text": "EKTA"}, source_ref=[])


    def test_normalization_preserves_non_arabic_combining_marks(self):
        result = self.registry.run("EKTA-ENG-NORMALIZE", {"text": "क़"})
        self.assertEqual(result.output["normalized_text"], "क़")

    def test_adapter_version_must_match_engine_declaration(self):
        adapter = type("WrongVersion", (), {
            "engine_id": "EKTA-ENG-NORMALIZE",
            "version": "0.2.0",
            "process": lambda self, payload: {},
        })()
        with self.assertRaises(ProcessingAdapterError):
            ProcessingAdapterRegistry(
                ProcessingEngineRegistry(ROOT), adapters=(adapter,)
            )

    def test_source_reference_must_be_string(self):
        with self.assertRaises(ProcessingAdapterError):
            self.registry.run("EKTA-ENG-NORMALIZE", {"text": "EKTA"}, source_ref=42)

    def test_provenance_payload_source_reference_must_be_string(self):
        with self.assertRaises(ProcessingAdapterError):
            self.registry.run(
                "EKTA-ENG-PROVENANCE", {"content": "EKTA", "source_ref": 42}
            )



    def test_bytes_content_is_hashable_through_registry(self):
        first = self.registry.run("EKTA-ENG-PROVENANCE", {"content": b"\\x00\\xff"})
        second = self.registry.run("EKTA-ENG-PROVENANCE", {"content": b"\\x00\\xff"})
        different = self.registry.run("EKTA-ENG-PROVENANCE", {"content": b"\\x00\\xfe"})
        self.assertEqual(first.output["content_sha256"], hashlib.sha256(b"\\x00\\xff").hexdigest())
        self.assertEqual(first.input_sha256, second.input_sha256)
        self.assertNotEqual(first.input_sha256, different.input_sha256)

    def test_payload_and_argument_source_refs_must_agree(self):
        result = self.registry.run(
            "EKTA-ENG-PROVENANCE",
            {"content": "EKTA", "source_ref": "fixture:one"},
        )
        self.assertEqual(result.provenance.source_ref, "fixture:one")
        self.assertNotIn("source_ref", result.output)
        with self.assertRaises(ProcessingAdapterError):
            self.registry.run(
                "EKTA-ENG-PROVENANCE",
                {"content": "EKTA", "source_ref": "fixture:one"},
                source_ref="fixture:two",
            )

    def test_run_id_must_be_a_string(self):
        with self.assertRaises(ProcessingAdapterError):
            self.registry.run("EKTA-ENG-NORMALIZE", {"text": "EKTA"}, run_id=123)

    def test_side_effecting_adapter_is_rejected_for_read_only_engine(self):
        class SideEffectProvenanceAdapter:
            engine_id = "EKTA-ENG-PROVENANCE"
            version = "0.1.0"
            side_effects = True

            def process(self, payload):
                return {"content_sha256": hashlib.sha256(b"x").hexdigest(), "byte_length": 1}

        with self.assertRaises(ProcessingAdapterError):
            ProcessingAdapterRegistry(
                ProcessingEngineRegistry(ROOT), adapters=(SideEffectProvenanceAdapter(),)
            )

    def test_custom_adapter_must_explicitly_declare_side_effects(self):
        class UndeclaredAdapter:
            engine_id = "EKTA-ENG-NORMALIZE"
            version = "0.1.0"

            def process(self, payload):
                return {"normalized_text": "x"}

        with self.assertRaises(ProcessingAdapterError):
            ProcessingAdapterRegistry(
                ProcessingEngineRegistry(ROOT), adapters=(UndeclaredAdapter(),)
            )


if __name__ == "__main__":
    unittest.main()
