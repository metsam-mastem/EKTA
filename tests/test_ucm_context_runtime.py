import tempfile
import unittest
from pathlib import Path

from ekta_runtime.ucm import ingest_bytes, open_store
from ekta_runtime.ucm_context import build_context


class UCMContextRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.db = open_store(self.root / "ucm.sqlite3")
        self.raw = self.root / "raw"

    def tearDown(self):
        self.db.close()
        self.temp.cleanup()

    def ingest(self, text, source, scope):
        return ingest_bytes(
            self.db, self.raw, text.encode(), source, "text/plain", scope=scope
        )

    def test_project_context_excludes_other_projects_and_unscoped_legacy_records(self):
        self.ingest("shared searchterm project alpha", "file:///alpha.txt",
                    {"visibility": "project", "project_id": "alpha"})
        self.ingest("shared searchterm project beta", "file:///beta.txt",
                    {"visibility": "project", "project_id": "beta"})
        ingest_bytes(self.db, self.raw, b"shared searchterm legacy",
                     "file:///legacy.txt", "text/plain")

        result = build_context(self.db, "searchterm", project_id="alpha")

        self.assertEqual([item["scope"]["project_id"] for item in result["records"]], ["alpha"])
        self.assertEqual(result["manifest"]["scope"]["project_id"], "alpha")
        self.assertEqual(result["manifest"]["excluded_scope_count"], 2)

    def test_global_records_require_explicit_opt_in(self):
        self.ingest("global searchterm", "file:///global.txt",
                    {"visibility": "global"})
        self.ingest("project searchterm", "file:///project.txt",
                    {"visibility": "project", "project_id": "alpha"})

        default = build_context(self.db, "searchterm", project_id="alpha")
        opted_in = build_context(
            self.db, "searchterm", project_id="alpha", include_global=True
        )

        self.assertEqual(len(default["records"]), 1)
        self.assertEqual(len(opted_in["records"]), 2)
        self.assertEqual(opted_in["manifest"]["global_included"], True)

    def test_tenant_scope_isolation_is_fail_closed(self):
        self.ingest("tenant searchterm one", "file:///tenant-one.txt",
                    {"visibility": "project", "project_id": "alpha", "tenant_id": "one"})
        self.ingest("tenant searchterm two", "file:///tenant-two.txt",
                    {"visibility": "project", "project_id": "alpha", "tenant_id": "two"})

        result = build_context(
            self.db, "searchterm", project_id="alpha", tenant_id="one"
        )

        self.assertEqual(len(result["records"]), 1)
        self.assertEqual(result["records"][0]["scope"]["tenant_id"], "one")

    def test_context_budget_is_enforced_without_truncating_records(self):
        self.ingest("budget searchterm " + "x" * 80, "file:///large.txt",
                    {"visibility": "project", "project_id": "alpha"})
        self.ingest("budget searchterm short", "file:///small.txt",
                    {"visibility": "project", "project_id": "alpha"})

        result = build_context(
            self.db, "budget", project_id="alpha", max_chars=30, max_records=10
        )

        self.assertLessEqual(result["manifest"]["included_chars"], 30)
        self.assertEqual(result["manifest"]["budget_skipped_count"], 1)
        self.assertTrue(all(len(item["content"]["text"]) <= 30 for item in result["records"]))

    def test_context_package_conforms_to_published_schema(self):
        import json
        from jsonschema import Draft202012Validator, FormatChecker

        self.ingest("schema searchterm content", "file:///schema.txt",
                    {"visibility": "project", "project_id": "alpha"})
        result = build_context(self.db, "searchterm", project_id="alpha")
        schema_path = Path(__file__).resolve().parents[1] / "schemas" / "ucm" / "context-package.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        Draft202012Validator(schema, format_checker=FormatChecker()).validate(result)

    def test_context_manifest_is_deterministic_for_same_snapshot(self):
        self.ingest("stable searchterm content", "file:///stable.txt",
                    {"visibility": "project", "project_id": "alpha"})

        first = build_context(self.db, "searchterm", project_id="alpha")
        second = build_context(self.db, "searchterm", project_id="alpha")

        self.assertEqual(first["manifest"]["context_digest"], second["manifest"]["context_digest"])
        self.assertEqual(first["manifest"]["memory_ids"], second["manifest"]["memory_ids"])

    def test_invalid_scope_is_rejected_at_ingestion(self):
        with self.assertRaises(ValueError):
            self.ingest("invalid", "file:///invalid.txt",
                        {"visibility": "project"})

    def test_invalid_context_budget_is_rejected(self):
        with self.assertRaises(ValueError):
            build_context(self.db, "x", project_id="alpha", max_chars=0)

    def test_invalid_scope_types_and_unknown_fields_are_rejected(self):
        for invalid_scope in (
            {"visibility": "project", "project_id": 7},
            {"visibility": "project", "project_id": "alpha", "tenant_id": ""},
            {"visibility": "project", "project_id": "alpha", "unexpected": "value"},
        ):
            with self.subTest(scope=invalid_scope):
                with self.assertRaises(ValueError):
                    self.ingest("invalid scope", "file:///invalid-scope.txt", invalid_scope)


if __name__ == "__main__":
    unittest.main()
