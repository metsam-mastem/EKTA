from __future__ import annotations

import unittest

from ganjoor.manifest import (
    GanjoorManifestError,
    discover_content_paths,
    index_shard_paths,
    manifest_content_path,
    path_from_full_url,
    validate_manifest,
    validate_relative_path,
)


def manifest_fixture():
    return {
        "SchemaVersion": 4,
        "GeneratedAtUtc": "2026-12-13T17:20:47Z",
        "PoetsCount": 1,
        "PoemsCount": 2,
        "PeopleCount": 0,
        "LocationsCount": 0,
        "GeoTagsCount": 0,
        "PersonTagsCount": 0,
        "LiteraryDevicesCount": 0,
        "LiteraryConceptsCount": 0,
        "LiteraryTagsCount": 0,
        "PersonIndexShardSize": 500,
        "IdIndexShardSize": 2000,
        "UrlTemplates": {
            "Poet": "poets/{poetSlug}/poet.json",
            "Category": "poets/{poetSlug}/{catPath}/_cat.json",
            "Poem": "poets/{poetSlug}/{catPath}/{poemSlug}.json",
            "PoetIdIndex": "index/poets-by-id.json",
            "CatIdIndexShard": "index/cats-by-id/{bucket}.json",
            "PoemIdIndexShard": "index/poems-by-id/{bucket}.json",
            "Locations": "locations.json",
            "People": "people.json",
            "PersonRelations": "person-relations.json",
            "PersonAffiliations": "person-affiliations.json",
            "GeoTags": "geotags.json",
            "PersonTagsIndexShard": "index/person-tags/{bucket}.json",
            "LiteraryDevices": "literary-devices.json",
            "LiteraryConcepts": "literary-concepts.json",
            "LiteraryTagSources": "literary-sources.json",
            "LiteraryTagsByDevice": "index/literary-tags/{deviceId}.json",
        },
        "Poets": [{"Id": 2, "Nickname": "حافظ", "FullUrl": "/hafez"}],
    }


class GanjoorManifestTests(unittest.TestCase):
    def test_validates_supported_schema_and_counts(self):
        manifest = validate_manifest(manifest_fixture())
        self.assertEqual(manifest.schema_version, 4)
        self.assertEqual(manifest.poems_count, 2)
        self.assertEqual(manifest.poets[0]["Id"], 2)

    def test_rejects_unknown_schema_version(self):
        raw = manifest_fixture()
        raw["SchemaVersion"] = 5
        with self.assertRaisesRegex(GanjoorManifestError, "UNSUPPORTED_SCHEMA_VERSION"):
            validate_manifest(raw)

    def test_rejects_manifest_count_mismatch(self):
        raw = manifest_fixture()
        raw["PoetsCount"] = 2
        with self.assertRaisesRegex(GanjoorManifestError, "POET_COUNT_MISMATCH"):
            validate_manifest(raw)

    def test_rejects_unsafe_full_url(self):
        with self.assertRaisesRegex(GanjoorManifestError, "UNSAFE_SOURCE_PATH"):
            path_from_full_url("/hafez/../private", "category")

    def test_rejects_encoded_path_separators(self):
        manifest = validate_manifest(manifest_fixture())
        for full_url in ("/hafez/ghazal%2Fprivate", "/hafez/ghazal%5cprivate"):
            with self.subTest(full_url=full_url):
                with self.assertRaisesRegex(GanjoorManifestError, "encoded path separator"):
                    manifest_content_path(manifest, full_url, "category")
        with self.assertRaisesRegex(GanjoorManifestError, "encoded path separator"):
            validate_relative_path("poets/hafez%2Fprivate/poet.json")

    def test_builds_category_and_poem_paths(self):
        self.assertEqual(path_from_full_url("/hafez", "category"), "poets/hafez/_cat.json")
        self.assertEqual(path_from_full_url("/hafez/ghazal", "category"), "poets/hafez/ghazal/_cat.json")
        self.assertEqual(path_from_full_url("/hafez/ghazal/sh1", "poem"), "poets/hafez/ghazal/sh1.json")

    def test_manifest_template_supports_root_level_poem_paths(self):
        manifest = validate_manifest(manifest_fixture())
        self.assertEqual(
            manifest_content_path(manifest, "/hafez/masnavi", "poem"),
            "poets/hafez/masnavi.json",
        )

    def test_index_shards_are_sorted_unique_and_zero_based(self):
        self.assertEqual(index_shard_paths([1, 2000, 2001, 4001, 2001], 2000), [0, 1, 2])
        self.assertEqual(index_shard_paths([], 2000), [])

    def test_discovers_nested_categories_and_poems_from_source_order(self):
        raw = manifest_fixture()
        manifest = validate_manifest(raw)
        payloads = {
            "poets/hafez/poet.json": {"Id": 2, "FullUrl": "/hafez"},
            "poets/hafez/_cat.json": {
                "Id": 9, "PoetId": 2, "ParentId": None, "FullUrl": "/hafez",
                "ChildCats": [{"Id": 24, "FullUrl": "/hafez/ghazal"}],
                "Poems": [{"Id": 100, "FullUrl": "/hafez/masnavi"}],
            },
            "poets/hafez/ghazal/_cat.json": {
                "Id": 24, "PoetId": 2, "ParentId": 9, "FullUrl": "/hafez/ghazal",
                "ChildCats": [],
                "Poems": [{"Id": 101, "FullUrl": "/hafez/ghazal/sh1"}],
            },
        }

        def fetch_json(path):
            return payloads[path]

        result = discover_content_paths(manifest, fetch_json)
        self.assertEqual(result["poets"], ["poets/hafez/poet.json"])
        self.assertEqual(result["categories"], [
            "poets/hafez/_cat.json",
            "poets/hafez/ghazal/_cat.json",
        ])
        self.assertEqual(result["poems"], [
            "poets/hafez/masnavi.json",
            "poets/hafez/ghazal/sh1.json",
        ])
        self.assertEqual(result["poem_ids"], [100, 101])

    def test_rejects_cross_poet_category_reference(self):
        manifest = validate_manifest(manifest_fixture())
        payloads = {
            "poets/hafez/poet.json": {"Id": 2, "FullUrl": "/hafez"},
            "poets/hafez/_cat.json": {
                "Id": 9, "PoetId": 999, "FullUrl": "/hafez",
                "ChildCats": [], "Poems": [],
            },
        }
        with self.assertRaisesRegex(GanjoorManifestError, "CATEGORY_POET_MISMATCH"):
            discover_content_paths(manifest, lambda path: payloads[path])


if __name__ == "__main__":
    unittest.main()
