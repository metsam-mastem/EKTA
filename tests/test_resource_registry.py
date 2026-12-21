import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "SOURCE" / "scripts"))
from resource_registry import build_registry, search_registry, validate_registry


class ResourceRegistryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        for directory in (
            "SOURCE/registry",
            "resources/design",
            "resources/office",
            "resources/acquisitions/github-actions/2026-12-20-resource-launch",
        ):
            (self.root / directory).mkdir(parents=True, exist_ok=True)

        def write(path, data):
            (self.root / path).write_text(json.dumps(data), encoding="utf-8")

        write("SOURCE/registry/catalog.json", {
            "schema_version": "0.1.0", "count": 1,
            "resources": [{
                "id": "lib-a", "name": "Library A", "category": "ui.components",
                "upstream_url": "https://github.com/acme/library-a",
                "license": {"code": "MIT", "model": "UNVERIFIED",
                            "data": "UNVERIFIED", "documentation": "UNVERIFIED"},
                "acquisition_mode": "GIT_REFERENCE", "offline_state": "METADATA_ONLY",
                "review_state": "METADATA_RECORDED", "artifact_refs": [],
                "checksum": None, "platforms": ["Linux"], "last_reviewed": None,
            }],
        })
        write("resources/design/manifest.json", {
            "assets": [{
                "id": "library-a-design", "title": "Library A Design",
                "topic": "components", "kind": "source-archive",
                "repository": "acme/library-a",
                "source_url": "https://github.com/acme/library-a/",
                "license": "MIT", "license_verified": True,
                "download_status": "queued",
            }],
        })
        write("resources/office/manifest.json", {
            "software": [{
                "id": "office-app", "name": "Office App", "kind": "suite",
                "official_page": "https://example.org/office", "license": "MIT",
            }],
            "template_catalogs": [{
                "id": "templates", "name": "Templates",
                "url": "https://example.org/templates", "scope": ["DOCX"],
            }],
            "direct_downloads": [{
                "id": "candidate-1", "title": "Template", "topic": "Business",
                "official_page": "https://example.org/template",
                "license": "pending-per-asset-verification", "status": "not-approved",
            }],
        })
        write(
            "resources/acquisitions/github-actions/2026-12-20-resource-launch/inventory.json",
            {
                "source": {
                    "run_id": 123, "artifact_id": 456, "artifact_name": "bundle",
                    "artifact_expires_at": "2027-01-03T00:00:00Z",
                },
                "assets": [{
                    "repository": "acme/library-a", "file": "library-a.zip",
                    "bytes": 42, "sha256": "a" * 64, "license_file_present": True,
                }],
            },
        )

    def tearDown(self):
        self.temp.cleanup()

    def test_build_joins_existing_acquisition_without_replacing_authorities(self):
        data = build_registry(self.root)
        design = next(x for x in data["records"] if x["record_id"] == "design:library-a-design")
        self.assertEqual(design["acquisition"]["state"], "ACQUIRED_AND_INSPECTED_TEMPORARY")
        self.assertEqual(design["acquisition"]["sha256"], "a" * 64)
        self.assertEqual(data["summary"]["source_catalog_count_status"], "PASS")
        self.assertEqual(data["summary"]["acquired_archive_count"], 1)

    def test_durable_release_and_acquisition_history_are_indexed(self):
        inventory_path = self.root / (
            "resources/acquisitions/github-actions/2026-12-20-resource-launch/inventory.json"
        )
        inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
        latest = {
            "source": {
                "run_id": 124, "artifact_id": 457, "artifact_name": "bundle-latest",
                "artifact_expires_at": "2027-01-04T00:00:00Z",
            },
            "assets": inventory["assets"],
            "durable_storage": {
                "provider": "github_releases", "state": "PUBLISHED",
                "tag": "resources-run-124", "release_url": "https://example.org/release/124",
                "published_at": "2026-12-21T00:00:00Z",
                "package_sha256": "b" * 64, "package_size_bytes": 2048,
                "assets": [{
                    "name": "bundle.zip",
                    "download_url": "https://example.org/release/124/bundle.zip",
                }],
            },
        }
        inventory["acquisition_runs"] = [
            {"source": inventory["source"], "assets": inventory["assets"]},
            latest,
        ]
        inventory["durable_storage"] = latest["durable_storage"]
        inventory_path.write_text(json.dumps(inventory), encoding="utf-8")

        data = build_registry(self.root)
        design = next(x for x in data["records"] if x["record_id"] == "design:library-a-design")
        self.assertEqual(data["summary"]["acquisition_run_count"], 2)
        self.assertEqual(design["acquisition"]["state"], "DURABLE_RELEASE_PUBLISHED")
        self.assertEqual(
            design["acquisition"]["durable_release"]["package_sha256"], "b" * 64
        )
        self.assertEqual(
            [x["workflow_run_id"] for x in data["acquisitions"]], [123, 124]
        )

    def test_duplicate_urls_are_reported_not_silently_removed(self):
        data = build_registry(self.root)
        self.assertEqual(data["summary"]["duplicate_url_group_count"], 1)
        self.assertEqual(len(data["records"]), 5)
        self.assertEqual(len(data["duplicate_groups"][0]["record_ids"]), 2)

    def test_search_and_validation(self):
        data = build_registry(self.root)
        self.assertEqual(len(search_registry(data, "Library A")), 2)
        self.assertEqual(len(search_registry(data, "a" * 64)), 1)
        self.assertEqual(validate_registry(data), [])


if __name__ == "__main__":
    unittest.main()
