import json
from pathlib import Path
import unittest
import sys
from jsonschema import validate

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))
from fastapi.testclient import TestClient
from ekta_runtime.api import app


class InventionSourceRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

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

    def test_read_only_api_exposes_validated_source_and_claim_registries(self):
        sources = self.client.get("/api/v1/inventions/sources")
        claims = self.client.get("/api/v1/inventions/claims")
        self.assertEqual(sources.status_code, 200)
        self.assertEqual(claims.status_code, 200)
        self.assertEqual(sources.json()["records"].__len__(), 6)
        self.assertEqual(claims.json()["records"].__len__(), 6)

    def test_read_only_api_keeps_portfolio_catalog_available(self):
        response = self.client.get("/api/v1/inventions/catalog")
        self.assertEqual(response.status_code, 200)
        expected = json.loads((ROOT / "data/inventions/catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(len(response.json()["records"]), len(expected["records"]))

    def test_source_claim_cross_references_are_bidirectional(self):
        sources = json.loads((ROOT / "data/inventions/source-register.json").read_text(encoding="utf-8"))["records"]
        claims = json.loads((ROOT / "data/inventions/claim-register.json").read_text(encoding="utf-8"))["records"]
        source_claims = {source["id"]: set(source["claims_supported"]) for source in sources}
        for claim in claims:
            for source_id in claim["source_ids"]:
                self.assertIn(claim["id"], source_claims[source_id])


if __name__ == "__main__":
    unittest.main()
