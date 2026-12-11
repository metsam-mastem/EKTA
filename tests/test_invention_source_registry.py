import json
from pathlib import Path
import unittest
from jsonschema import validate

ROOT = Path(__file__).resolve().parents[1]


class InventionSourceRegistryTests(unittest.TestCase):
    def test_source_records_match_schema_and_are_revision_pinned(self):
        schema = json.loads((ROOT / "schemas/source-record.schema.json").read_text(encoding="utf-8"))
        registry = json.loads((ROOT / "data/inventions/source-register.json").read_text(encoding="utf-8"))
        self.assertEqual(len(registry["records"]), 6)
        for record in registry["records"]:
            validate(instance=record, schema=schema)
            self.assertRegex(record["revision"], r"^[a-f0-9]{40}$")
            self.assertEqual(record["accessed_on"], registry["accessed_on"])

    def test_claims_use_existing_ekta_claim_schema(self):
        schema = json.loads((ROOT / "schemas/claim.schema.json").read_text(encoding="utf-8"))
        registry = json.loads((ROOT / "data/inventions/claim-register.json").read_text(encoding="utf-8"))
        source_ids = {item["id"] for item in json.loads(
            (ROOT / "data/inventions/source-register.json").read_text(encoding="utf-8")
        )["records"]}
        self.assertEqual(len(registry["records"]), 6)
        for claim in registry["records"]:
            validate(instance=claim, schema=schema)
            self.assertTrue(set(claim["source_ids"]).issubset(source_ids))

    def test_source_claim_cross_references_are_bidirectional(self):
        sources = json.loads((ROOT / "data/inventions/source-register.json").read_text(encoding="utf-8"))["records"]
        claims = json.loads((ROOT / "data/inventions/claim-register.json").read_text(encoding="utf-8"))["records"]
        source_claims = {source["id"]: set(source["claims_supported"]) for source in sources}
        for claim in claims:
            for source_id in claim["source_ids"]:
                self.assertIn(claim["id"], source_claims[source_id])


if __name__ == "__main__":
    unittest.main()
