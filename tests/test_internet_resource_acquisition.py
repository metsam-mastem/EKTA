import json
from pathlib import Path

import pytest
import jsonschema

from tools.internet_resource_acquisition import load_manifest, build_plan


def write_manifest(tmp_path: Path, resources):
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps({"schema_version": "1.0.0", "resources": resources}), encoding="utf-8")
    return path


def resource(**overrides):
    item = {
        "id": "sample-docs",
        "name": "Sample documentation archive",
        "url": "https://example.org/archive.zip",
        "allowed_hosts": ["example.org"],
        "destination": "archives/sample.zip",
        "max_bytes": 1048576,
        "priority": 50,
    }
    item.update(overrides)
    return item


def test_manifest_accepts_https_resource_with_explicit_host_allowlist(tmp_path):
    manifest = load_manifest(write_manifest(tmp_path, [resource()]))
    assert manifest["resources"][0]["id"] == "sample-docs"


def test_plan_is_metadata_only_and_does_not_create_output(tmp_path):
    path = write_manifest(tmp_path, [resource()])
    manifest = load_manifest(path)
    plan = build_plan(manifest)
    assert plan[0]["id"] == "sample-docs"
    assert plan[0]["destination"] == "archives/sample.zip"
    assert not (tmp_path / "build").exists()


def test_manifest_rejects_host_not_in_allowlist(tmp_path):
    with pytest.raises(ValueError, match="allowlist"):
        load_manifest(write_manifest(tmp_path, [resource(allowed_hosts=["other.example"])]))


def test_manifest_rejects_duplicate_resource_ids(tmp_path):
    with pytest.raises(ValueError, match="duplicate"):
        load_manifest(write_manifest(tmp_path, [resource(), resource(destination="other.zip")]))


def test_manifest_rejects_path_traversal(tmp_path):
    with pytest.raises(ValueError, match="destination"):
        load_manifest(write_manifest(tmp_path, [resource(destination="../outside.zip")]))


def test_manifest_rejects_unbounded_or_invalid_size(tmp_path):
    with pytest.raises(ValueError, match="max_bytes"):
        load_manifest(write_manifest(tmp_path, [resource(max_bytes=0)]))

def test_manifest_rejects_windows_path_separators_and_drive_prefixes(tmp_path):
    with pytest.raises(ValueError, match="destination"):
        load_manifest(write_manifest(tmp_path, [resource(destination=r"..\\outside.zip")]))
    with pytest.raises(ValueError, match="destination"):
        load_manifest(write_manifest(tmp_path, [resource(destination="C:/outside.zip")]))

def test_committed_manifest_conforms_to_json_schema():
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "integrations/internet-resource-acquisition/registry/resource-manifest.json").read_text(encoding="utf-8"))
    schema = json.loads((root / "schemas/internet-resource-acquisition-manifest.schema.json").read_text(encoding="utf-8"))
    jsonschema.validate(instance=manifest, schema=schema)
