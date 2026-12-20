import json
from pathlib import Path

import pytest

from scripts.huggingface_resource_worker import load_catalog, plan


def test_catalog_is_valid_and_has_unique_ids():
    catalog = load_catalog()
    ids = [item["id"] for item in catalog["tools"]]
    assert len(ids) >= 10
    assert len(ids) == len(set(ids))


def test_plan_is_metadata_only():
    catalog = load_catalog()
    entries = plan(catalog)
    assert entries
    assert all(entry["repo"].startswith("https://github.com/") for entry in entries)


def test_rejects_non_github_repository(tmp_path: Path):
    catalog_path = tmp_path / "catalog.json"
    catalog_path.write_text(
        json.dumps({"schema_version": "1.0.0", "tools": [{
            "id": "unsafe", "repo": "https://example.com/unsafe.git"
        }]}),
        encoding="utf-8",
    )
    with pytest.raises(ValueError):
        load_catalog(catalog_path)
