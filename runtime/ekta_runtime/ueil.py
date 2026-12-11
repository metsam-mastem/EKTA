"""Read-only UEIL capability and deployment catalog repository."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, SchemaError, ValidationError


class UEILRepositoryError(ValueError):
    """Raised when a UEIL catalog or schema is invalid."""


class UEILRepository:
    """Load and validate static UEIL catalogs; expose read-only projections."""

    def __init__(self, root: Path):
        self.root = root.resolve()
        schema_root = self.root / "schemas"
        catalog_root = self.root / "catalogs" / "ueil"

        self.capability_schema = self._read_json(schema_root / "ueil-capability.schema.json")
        try:
            Draft202012Validator.check_schema(self.capability_schema)
            self.capability_catalog = self._read_json(catalog_root / "capabilities.json")
            Draft202012Validator(self.capability_schema).validate(self.capability_catalog)
        except (SchemaError, ValidationError) as exc:
            raise UEILRepositoryError("UEIL capability catalog failed schema validation") from exc

        self.deployment_catalog = self._read_json(catalog_root / "deployment-profiles.json")
        self._validate_deployment_catalog()

    @staticmethod
    def _read_json(path: Path) -> dict[str, Any]:
        try:
            value = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise UEILRepositoryError(f"Unable to load UEIL catalog: {path.name}") from exc
        if not isinstance(value, dict):
            raise UEILRepositoryError(f"UEIL catalog root must be an object: {path.name}")
        return value

    def _validate_deployment_catalog(self) -> None:
        catalog = self.deployment_catalog
        if set(catalog) != {"catalog_version", "status", "profiles"}:
            raise UEILRepositoryError("UEIL deployment catalog has unexpected fields")
        if catalog.get("catalog_version") != "0.1.0" or catalog.get("status") != "PROPOSED":
            raise UEILRepositoryError("Unsupported UEIL deployment catalog version or status")
        profiles = catalog.get("profiles")
        if not isinstance(profiles, list) or not profiles:
            raise UEILRepositoryError("UEIL deployment profiles must be a non-empty array")

        seen: set[str] = set()
        required = {
            "profile_id", "name", "network_required",
            "cloud_enabled_by_default", "device_actuation_default", "target",
        }
        for profile in profiles:
            if not isinstance(profile, dict) or set(profile) != required:
                raise UEILRepositoryError("UEIL deployment profile has an invalid shape")
            profile_id = profile.get("profile_id")
            if not isinstance(profile_id, str) or not profile_id or profile_id in seen:
                raise UEILRepositoryError("UEIL deployment profile IDs must be unique non-empty strings")
            seen.add(profile_id)
            if type(profile.get("network_required")) is not bool:
                raise UEILRepositoryError("network_required must be a boolean")
            if profile.get("cloud_enabled_by_default") is not False:
                raise UEILRepositoryError("Cloud execution must remain disabled by default")
            if profile.get("device_actuation_default") != "DENY":
                raise UEILRepositoryError("Physical device actuation must default to DENY")
            if not all(isinstance(profile.get(key), str) and profile[key] for key in ("name", "target")):
                raise UEILRepositoryError("Deployment profile name and target are required")

    def list_capabilities(
        self,
        domain: str | None = None,
        risk_class: str | None = None,
    ) -> dict[str, Any]:
        items = self.capability_catalog["capabilities"]
        if domain:
            items = [item for item in items if item["domain"] == domain]
        if risk_class:
            items = [item for item in items if item["risk_class"] == risk_class]
        return {
            "catalog_version": self.capability_catalog["catalog_version"],
            "status": self.capability_catalog["status"],
            "authority": self.capability_catalog["authority"],
            "items": [dict(item) for item in items],
            "count": len(items),
        }

    def get_capability(self, capability_id: str) -> dict[str, Any] | None:
        for item in self.capability_catalog["capabilities"]:
            if item["capability_id"] == capability_id:
                return dict(item)
        return None

    def list_deployment_profiles(self) -> dict[str, Any]:
        items = [dict(item) for item in self.deployment_catalog["profiles"]]
        return {
            "catalog_version": self.deployment_catalog["catalog_version"],
            "status": self.deployment_catalog["status"],
            "items": items,
            "count": len(items),
        }

    def get_deployment_profile(self, profile_id: str) -> dict[str, Any] | None:
        for item in self.deployment_catalog["profiles"]:
            if item["profile_id"] == profile_id:
                return dict(item)
        return None
