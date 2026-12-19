"""Read-only projection of EKTA's canonical plugin registry for JARYAN CRX.

Registry metadata is descriptive input, never an authorization grant. Trust and
offline capability are opt-in declarations and are not inferred.
"""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

import yaml
from typing import Any


class RegistryCatalogError(ValueError):
    """Raised when the canonical registry cannot be projected safely."""


def _string_list(record: Mapping[str, Any], field: str, plugin_id: str) -> list[str]:
    value = record.get(field, [])
    if not isinstance(value, list) or any(
        not isinstance(item, str) or not item.strip() for item in value
    ):
        raise RegistryCatalogError(
            f"plugin {plugin_id!r}: {field} must be a list of non-empty strings"
        )
    return sorted(set(item.strip() for item in value))


def project_plugin_registry(registry: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Project plugin records into ECCS-compatible candidates deterministically.

    Only status='available' is considered available. A plugin is trusted only
    when trust_level='verified' is explicitly present. Offline support is true
    only when the registry explicitly declares offline: true.
    """
    if not isinstance(registry, Mapping):
        raise RegistryCatalogError("registry must be a mapping")

    plugins = registry.get("plugins")
    if not isinstance(plugins, list):
        raise RegistryCatalogError("registry.plugins must be a list")

    projected: list[dict[str, Any]] = []
    seen: set[str] = set()
    for record in plugins:
        if not isinstance(record, Mapping):
            raise RegistryCatalogError("each plugin record must be a mapping")

        plugin_id = record.get("plugin_id")
        if not isinstance(plugin_id, str) or not plugin_id.strip():
            raise RegistryCatalogError("each plugin requires a non-empty plugin_id")
        plugin_id = plugin_id.strip()
        if plugin_id in seen:
            raise RegistryCatalogError(f"duplicate plugin_id: {plugin_id}")
        seen.add(plugin_id)

        status = record.get("status")
        if not isinstance(status, str) or not status.strip():
            raise RegistryCatalogError(f"plugin {plugin_id!r}: status must be a non-empty string")

        execution_mode = record.get("execution_mode", "")
        if not isinstance(execution_mode, str):
            raise RegistryCatalogError(
                f"plugin {plugin_id!r}: execution_mode must be a string"
            )

        offline = record.get("offline", False)
        if not isinstance(offline, bool):
            raise RegistryCatalogError(f"plugin {plugin_id!r}: offline must be boolean")

        priority = record.get("priority", 0)
        if type(priority) is not int:
            raise RegistryCatalogError(f"plugin {plugin_id!r}: priority must be an integer")

        projected.append({
            "adapter_id": plugin_id,
            "status": "available" if status.strip() == "available" else status.strip(),
            "trusted": record.get("trust_level") == "verified",
            "capabilities": _string_list(record, "capabilities", plugin_id),
            "permissions": _string_list(record, "permissions", plugin_id),
            "platforms": _string_list(record, "platforms", plugin_id),
            "offline": offline,
            "execution_mode": execution_mode.strip(),
            "priority": priority,
        })

    return sorted(projected, key=lambda item: item["adapter_id"])

def load_plugin_registry(path: str | Path) -> list[dict[str, Any]]:
    """Load and project a YAML registry file without executing plugin code."""
    try:
        with Path(path).open("r", encoding="utf-8") as stream:
            registry = yaml.safe_load(stream)
    except (OSError, yaml.YAMLError) as exc:
        raise RegistryCatalogError(f"cannot load plugin registry: {exc}") from exc
    return project_plugin_registry(registry)
