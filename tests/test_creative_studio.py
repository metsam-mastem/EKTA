import json
from pathlib import Path

import pytest

from ekta_runtime.creative_studio import (
    CreativeStudioError,
    load_model_registry,
    validate_model_descriptor,
)

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "projects/jaryan-creative-studio/registries/models.json"
SCHEMA = ROOT / "schemas/creative-studio-model.schema.json"


def test_model_registry_loads_in_deterministic_order():
    models = load_model_registry(REGISTRY, SCHEMA)
    assert models
    assert [item["model_id"] for item in models] == sorted(
        item["model_id"] for item in models
    )


def test_model_registry_rejects_duplicate_ids(tmp_path):
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    registry["models"].append(dict(registry["models"][0]))
    path = tmp_path / "models.json"
    path.write_text(json.dumps(registry), encoding="utf-8")

    with pytest.raises(CreativeStudioError, match="Duplicate model_id"):
        load_model_registry(path, SCHEMA)


def test_model_descriptor_rejects_unknown_capability():
    descriptor = json.loads(REGISTRY.read_text(encoding="utf-8"))["models"][0]
    descriptor["task_capabilities"] = ["video.magic"]
    with pytest.raises(CreativeStudioError):
        validate_model_descriptor(descriptor, SCHEMA)


def test_registry_loader_does_not_require_model_weights_or_provider_credentials():
    models = load_model_registry(REGISTRY, SCHEMA)
    assert all("source" in item and "license" in item for item in models)
    assert all("api_key" not in item and "weights_path" not in item for item in models)
