"""Read-only foundations for JARYAN Creative Studio.

This module validates the static model catalog. It deliberately does not load
model weights, install dependencies, call providers, spawn processes, or edit media.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator


class CreativeStudioError(ValueError):
    """Raised when a Creative Studio registry or descriptor is invalid."""


def _load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise CreativeStudioError(f"Unable to read JSON file: {path}") from exc


def validate_model_descriptor(
    descriptor: dict[str, Any], schema_path: Path
) -> None:
    """Validate one model descriptor against the supplied JSON Schema."""
    schema = _load_json(schema_path)
    errors = sorted(
        Draft202012Validator(schema).iter_errors(descriptor),
        key=lambda error: list(error.absolute_path),
    )
    if errors:
        detail = "; ".join(
            f"{'/'.join(map(str, error.absolute_path)) or '$'}: {error.message}"
            for error in errors
        )
        raise CreativeStudioError(detail)


def load_model_registry(
    registry_path: Path, schema_path: Path
) -> list[dict[str, Any]]:
    """Load and validate a static registry; never execute or download models."""
    registry = _load_json(registry_path)
    if not isinstance(registry, dict) or not isinstance(registry.get("models"), list):
        raise CreativeStudioError("Registry must contain a models array")

    model_ids: set[str] = set()
    for descriptor in registry["models"]:
        if not isinstance(descriptor, dict):
            raise CreativeStudioError("Each model descriptor must be an object")
        validate_model_descriptor(descriptor, schema_path)
        model_id = descriptor["model_id"]
        if model_id in model_ids:
            raise CreativeStudioError(f"Duplicate model_id: {model_id}")
        model_ids.add(model_id)

    return sorted(registry["models"], key=lambda item: item["model_id"])
