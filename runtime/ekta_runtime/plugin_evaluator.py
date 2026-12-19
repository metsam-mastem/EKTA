"""Deterministic, non-executing evaluator for EKTA plugin manifests.

The evaluator inspects declarative metadata only. It never imports plugins,
spawns processes, accesses devices, resolves network resources, or grants
capabilities. Evidence and runtime behavior are explicitly reported as NOT RUN.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator


class PluginEvaluationError(ValueError):
    """Raised when the registry cannot be read or evaluated."""


def _finding(code: str, message: str, severity: str = "error", plugin_id: str | None = None) -> dict[str, Any]:
    item: dict[str, Any] = {"code": code, "severity": severity, "message": message}
    if plugin_id is not None:
        item["plugin_id"] = plugin_id
    return item


def evaluate_plugin_registry(root: Path) -> dict[str, Any]:
    """Evaluate registry structure and policy consistency without executing plugins."""
    root = Path(root)
    registry_path = root / "orchestration" / "plugins.yml"
    schema_path = root / "schemas" / "plugin-manifest.schema.json"
    try:
        registry = yaml.safe_load(registry_path.read_text(encoding="utf-8"))
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, yaml.YAMLError, json.JSONDecodeError) as exc:
        raise PluginEvaluationError("Registry or manifest schema is missing or unreadable") from exc

    if not isinstance(registry, dict) or not isinstance(registry.get("plugins"), list):
        raise PluginEvaluationError("Registry must contain a plugins list")
    if not isinstance(registry.get("policy"), dict):
        raise PluginEvaluationError("Registry must contain a policy object")

    validator = Draft202012Validator(schema)
    policy = registry["policy"]
    findings: list[dict[str, Any]] = []

    required_policy = {
        "execution_default": "deny",
        "dynamic_code_loading": False,
        "require_explicit_capability_grants": True,
    }
    for key, expected in required_policy.items():
        if policy.get(key) != expected:
            findings.append(_finding(
                "unsafe_registry_policy",
                f"Policy {key!r} must be {expected!r}; found {policy.get(key)!r}.",
            ))

    entries = registry["plugins"]
    by_id: dict[str, dict[str, Any]] = {}
    for index, manifest in enumerate(entries):
        if not isinstance(manifest, dict):
            findings.append(_finding("manifest_not_object", f"Manifest at index {index} is not an object."))
            continue
        plugin_id = manifest.get("plugin_id")
        if not isinstance(plugin_id, str) or not plugin_id.strip():
            findings.append(_finding("plugin_id_missing", f"Manifest at index {index} has no valid plugin_id."))
            continue
        if plugin_id in by_id:
            findings.append(_finding("duplicate_plugin_id", f"Duplicate plugin_id {plugin_id!r}.", plugin_id=plugin_id))
            continue
        by_id[plugin_id] = manifest
        for error in sorted(validator.iter_errors(manifest), key=lambda err: list(err.absolute_path)):
            location = ".".join(str(part) for part in error.absolute_path) or "$"
            findings.append(_finding(
                "manifest_schema_violation",
                f"{location}: {error.message}",
                plugin_id=plugin_id,
            ))

        if manifest.get("status") == "available" and manifest.get("execution_mode") == "manual_handoff":
            findings.append(_finding(
                "availability_execution_mismatch",
                "A manual_handoff manifest cannot claim available execution status.",
                plugin_id=plugin_id,
            ))

        schema_refs: list[Any] = []
        for field in ("input_schemas", "output_schemas"):
            refs = manifest.get(field, [])
            if isinstance(refs, list):
                schema_refs.extend(refs)
            elif refs is not None:
                findings.append(_finding(
                    "invalid_schema_reference_list",
                    f"{field} must be a list of repository-relative paths.",
                    plugin_id=plugin_id,
                ))
        for schema_ref in schema_refs:
            if (
                not isinstance(schema_ref, str)
                or not schema_ref
                or Path(schema_ref).is_absolute()
                or "\\" in schema_ref
                or ".." in Path(schema_ref).parts
            ):
                findings.append(_finding(
                    "unsafe_schema_reference",
                    f"Schema reference {schema_ref!r} must be a repository-relative path without traversal.",
                    plugin_id=plugin_id,
                ))
                continue
            resolved_ref = (root / schema_ref).resolve()
            try:
                resolved_ref.relative_to(root.resolve())
            except ValueError:
                findings.append(_finding(
                    "unsafe_schema_reference",
                    f"Schema reference {schema_ref!r} resolves outside the repository root.",
                    plugin_id=plugin_id,
                ))
                continue
            if not resolved_ref.is_file():
                findings.append(_finding(
                    "schema_reference_missing",
                    f"Referenced schema {schema_ref!r} does not exist.",
                    plugin_id=plugin_id,
                ))

    graph: dict[str, list[str]] = {}
    for plugin_id, manifest in by_id.items():
        dependencies = manifest.get("dependencies", [])
        if not isinstance(dependencies, list):
            continue
        graph[plugin_id] = []
        for dependency in dependencies:
            if not isinstance(dependency, str) or not dependency:
                findings.append(_finding(
                    "dependency_invalid",
                    f"Dependency reference {dependency!r} must be a non-empty plugin ID.",
                    plugin_id=plugin_id,
                ))
            elif dependency not in by_id:
                findings.append(_finding(
                    "dependency_missing",
                    f"Dependency {dependency!r} is not registered.",
                    plugin_id=plugin_id,
                ))
            else:
                graph[plugin_id].append(dependency)

    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(plugin_id: str) -> None:
        if plugin_id in visiting:
            findings.append(_finding("dependency_cycle", f"Dependency cycle includes {plugin_id!r}.", plugin_id=plugin_id))
            return
        if plugin_id in visited:
            return
        visiting.add(plugin_id)
        for dependency in graph.get(plugin_id, []):
            visit(dependency)
        visiting.remove(plugin_id)
        visited.add(plugin_id)

    for plugin_id in sorted(graph):
        visit(plugin_id)

    findings.sort(key=lambda item: (item.get("plugin_id", ""), item["code"], item["message"]))
    errors = sum(item["severity"] == "error" for item in findings)
    return {
        "evaluator": "ekta.plugin_registry.static",
        "evaluator_version": "0.1.0",
        "status": "FAIL" if errors else "PASS",
        "mode": "static_non_executing",
        "execution_enabled": False,
        "plugins_total": len(entries),
        "plugins_indexed": len(by_id),
        "findings_total": len(findings),
        "errors_total": errors,
        "findings": findings,
        "checks": {
            "manifest_schema": "PASS" if not any(item["code"] == "manifest_schema_violation" for item in findings) else "FAIL",
            "dependency_integrity": "PASS" if not any(item["code"] in {"dependency_missing", "dependency_cycle"} for item in findings) else "FAIL",
            "registry_policy": "PASS" if not any(item["code"] == "unsafe_registry_policy" for item in findings) else "FAIL",
            "runtime_execution": "NOT RUN",
            "external_evidence_verification": "NOT RUN",
            "permission_grant_verification": "NOT RUN",
        },
        "notice": "Static metadata evaluation only; PASS does not certify runtime safety, provenance, permissions, or plugin behavior.",
    }
