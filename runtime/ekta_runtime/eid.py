"""Read-only EID case repository with schema and referential-integrity checks."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import jsonschema
import yaml


class EIDDataError(ValueError):
    """Raised when canonical EID data cannot be loaded safely."""


class EIDRepository:
    def __init__(self, root: Path):
        self.root = root.resolve()
        eid_root = self.root / "encyclopedia" / "electronics" / "eid"
        self.case_root = eid_root / "cases"
        self.schema_root = eid_root / "schemas"
        self.schema_path = self.schema_root / "eid-case.schema.json"
        schema_errors = self.validate_schemas()
        if schema_errors:
            raise EIDDataError("EID schema inventory invalid: " + "; ".join(schema_errors))
        self.schema = self.schemas.get("eid-case.schema.json")
        if self.schema is None:
            raise EIDDataError("EID case schema is missing")
        self.validator = jsonschema.Draft202012Validator(
            self.schema, format_checker=jsonschema.FormatChecker()
        )
        self.taxonomy_root = self.root / "encyclopedia" / "electronics" / "eid" / "taxonomy"
        self.component_taxonomy = self._load_yaml(self.taxonomy_root / "component-classes.yml")
        self.package_taxonomy = self._load_yaml(self.taxonomy_root / "package-families.yml")
        taxonomy_errors = self.validate_taxonomies()
        if taxonomy_errors:
            raise EIDDataError("EID taxonomy invalid: " + "; ".join(taxonomy_errors))
        self.cases: dict[str, dict[str, Any]] = {}
        if self.case_root.exists():
            allowed_root = eid_root.resolve()
            resolved_case_root = self.case_root.resolve()
            if not resolved_case_root.is_relative_to(allowed_root):
                raise EIDDataError("EID case directory escapes the EID data root")
            for path in sorted(self.case_root.glob("*.json")):
                try:
                    resolved = path.resolve(strict=True)
                    if not resolved.is_relative_to(resolved_case_root) or not resolved.is_file():
                        raise EIDDataError(f"{path}: case path escapes the EID cases directory")
                    record = json.loads(resolved.read_text(encoding="utf-8"))
                except EIDDataError:
                    raise
                except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
                    raise EIDDataError(f"{path}: invalid or unreadable JSON: {exc}") from exc
                errors = self.validate_case(record)
                if errors:
                    raise EIDDataError(f"{path}: " + "; ".join(errors))
                case_id = record["case_id"]
                if path.stem != case_id:
                    raise EIDDataError(f"{path}: filename must match case_id {case_id}")
                if case_id in self.cases:
                    raise EIDDataError(f"Duplicate EID case ID: {case_id}")
                self.cases[case_id] = record

    def validate_schemas(self) -> list[str]:
        """Validate every EID JSON Schema, not only the active case schema."""
        self.schemas: dict[str, dict[str, Any]] = {}
        errors: list[str] = []
        eid_root = (self.root / "encyclopedia" / "electronics" / "eid").resolve()
        root = self.schema_root.resolve()
        if not root.is_relative_to(eid_root):
            return ["EID schema directory escapes the EID data root"]
        if not root.is_dir():
            return ["EID schema directory is missing"]
        for path in sorted(self.schema_root.glob("*.schema.json")):
            try:
                resolved = path.resolve(strict=True)
                if not resolved.is_relative_to(root) or not resolved.is_file():
                    errors.append(f"{path}: schema path escapes EID schema directory")
                    continue
                schema = json.loads(resolved.read_text(encoding="utf-8"))
                jsonschema.Draft202012Validator.check_schema(schema)
            except (OSError, UnicodeDecodeError, json.JSONDecodeError, jsonschema.SchemaError) as exc:
                errors.append(f"{path}: invalid JSON Schema: {exc}")
                continue
            self.schemas[path.name] = schema
        if "eid-case.schema.json" not in self.schemas:
            errors.append("eid-case.schema.json is missing")
        return errors

    def _load_yaml(self, path: Path) -> dict[str, Any]:
        try:
            eid_root = (self.root / "encyclopedia" / "electronics" / "eid").resolve()
            taxonomy_root = path.parent.resolve()
            resolved = path.resolve(strict=True)
            if (
                not taxonomy_root.is_relative_to(eid_root)
                or not resolved.is_relative_to(taxonomy_root)
                or not resolved.is_file()
            ):
                raise EIDDataError(f"EID taxonomy path escapes taxonomy directory: {path}")
            value = yaml.safe_load(resolved.read_text(encoding="utf-8"))
        except EIDDataError:
            raise
        except (OSError, UnicodeDecodeError, yaml.YAMLError) as exc:
            raise EIDDataError(f"Unable to load EID taxonomy {path}: {exc}") from exc
        if not isinstance(value, dict):
            raise EIDDataError(f"EID taxonomy must be a YAML mapping: {path}")
        return value

    def validate_taxonomies(self) -> list[str]:
        errors: list[str] = []
        classes = self.component_taxonomy.get("classes", [])
        if not isinstance(classes, list) or not classes:
            errors.append("component taxonomy must contain a non-empty classes list")
            classes = []
        class_ids = [item.get("id") for item in classes if isinstance(item, dict)]
        if len(class_ids) != len(set(class_ids)):
            errors.append("component taxonomy contains duplicate class IDs")
        known = {value for value in class_ids if isinstance(value, str)}
        roots = [item for item in classes if isinstance(item, dict) and item.get("parent_id") is None]
        if len(roots) != 1:
            errors.append(f"component taxonomy must have exactly one root; found {len(roots)}")
        parent_map = {
            item["id"]: item.get("parent_id")
            for item in classes
            if isinstance(item, dict) and isinstance(item.get("id"), str)
        }
        cycle_nodes: set[str] = set()
        for start in parent_map:
            trail: set[str] = set()
            cursor: str | None = start
            while cursor is not None and cursor in parent_map:
                if cursor in trail:
                    cycle_nodes.add(cursor)
                    break
                trail.add(cursor)
                cursor = parent_map[cursor]
        if cycle_nodes:
            errors.append("component taxonomy contains parent cycle(s): " + ", ".join(sorted(cycle_nodes)))
        for item in classes:
            if not isinstance(item, dict):
                errors.append("component taxonomy entries must be mappings")
                continue
            if not item.get("id") or not item.get("label"):
                errors.append("component taxonomy entries require id and label")
            parent = item.get("parent_id")
            if parent is not None and parent not in known:
                errors.append(f"component class {item.get('id')} references unknown parent {parent}")
        packages = self.package_taxonomy.get("families", [])
        if not isinstance(packages, list) or not packages:
            errors.append("package taxonomy must contain a non-empty families list")
            packages = []
        package_ids = [item.get("id") for item in packages if isinstance(item, dict)]
        if len(package_ids) != len(set(package_ids)):
            errors.append("package taxonomy contains duplicate package IDs")
        allowed_mounting = {"through-hole", "surface-mount", "panel-or-baseplate", "unknown"}
        for item in packages:
            if not isinstance(item, dict):
                errors.append("package taxonomy entries must be mappings")
                continue
            if not item.get("id") or not item.get("label"):
                errors.append("package taxonomy entries require id and label")
            if item.get("mounting") not in allowed_mounting:
                errors.append(f"package family {item.get('id')} has unsupported mounting type")
        return errors

    @staticmethod
    def _records(value: Any) -> list[dict[str, Any]]:
        if not isinstance(value, list):
            return []
        return [item for item in value if isinstance(item, dict)]

    @staticmethod
    def _ids(items: list[dict[str, Any]], field: str) -> tuple[set[str], list[str]]:
        values = [item.get(field) for item in items if isinstance(item, dict)]
        present = [value for value in values if isinstance(value, str) and value]
        seen: set[str] = set()
        duplicates: set[str] = set()
        for value in present:
            if value in seen:
                duplicates.add(value)
            seen.add(value)
        return seen, [f"duplicate {field}: {value}" for value in sorted(duplicates)]

    def validate_case(self, case: dict[str, Any]) -> list[str]:
        if not isinstance(case, dict):
            return ["case must be a JSON object"]
        errors = [
            f"schema at {'.'.join(str(part) for part in error.path) or 'root'}: {error.message}"
            for error in sorted(self.validator.iter_errors(case), key=lambda item: list(item.path))
        ]
        collections = {
            "evidence_id": case.get("evidence", []),
            "observation_id": case.get("observations", []),
            "marking_id": case.get("markings", []),
            "candidate_id": case.get("candidates", []),
            "source_id": case.get("sources", []),
            "claim_id": case.get("claims", []),
            "test_id": case.get("tests", []),
        }
        registries: dict[str, set[str]] = {}
        for field, items in collections.items():
            if not isinstance(items, list):
                continue
            registries[field] = self._ids(items, field)[0]
            errors.extend(self._ids(items, field)[1])

        evidence_ids = registries.get("evidence_id", set())
        source_ids = registries.get("source_id", set())
        for observation in self._records(case.get("observations", [])):
            ref = observation.get("evidence_id")
            if ref and ref not in evidence_ids:
                errors.append(f"observation references unknown evidence_id: {ref}")
        for marking in self._records(case.get("markings", [])):
            ref = marking.get("evidence_id")
            if ref and ref not in evidence_ids:
                errors.append(f"marking references unknown evidence_id: {ref}")
        for evidence in self._records(case.get("evidence", [])):
            ref = evidence.get("derived_from")
            if ref and ref not in evidence_ids:
                errors.append(f"evidence references unknown derived_from evidence_id: {ref}")
        for candidate in self._records(case.get("candidates", [])):
            for ref in candidate.get("supporting_evidence", []):
                if ref not in evidence_ids:
                    errors.append(f"candidate references unknown evidence_id: {ref}")
            for ref in candidate.get("supporting_sources", []):
                if ref not in source_ids:
                    errors.append(f"candidate references unknown source_id: {ref}")
        for claim in self._records(case.get("claims", [])):
            for ref in claim.get("evidence_ids", []):
                if ref not in evidence_ids:
                    errors.append(f"claim references unknown evidence_id: {ref}")
            for ref in claim.get("source_ids", []):
                if ref not in source_ids:
                    errors.append(f"claim references unknown source_id: {ref}")
        for test in self._records(case.get("tests", [])):
            for ref in test.get("result_evidence_ids", []):
                if ref not in evidence_ids:
                    errors.append(f"test references unknown evidence_id: {ref}")

        decision = case.get("decision", {})
        if isinstance(decision, dict) and decision.get("identity_status") == "VERIFIED":
            for field in ("manufacturer", "exact_mpn", "package"):
                if not str(decision.get(field, "")).strip():
                    errors.append(f"VERIFIED requires {field}")
            datasheet_id = decision.get("datasheet_source_id")
            if not datasheet_id:
                errors.append("VERIFIED requires datasheet_source_id")
            elif datasheet_id not in source_ids:
                errors.append(f"VERIFIED references unknown datasheet_source_id: {datasheet_id}")
            else:
                source = next(item for item in self._records(case.get("sources", [])) if item.get("source_id") == datasheet_id)
                if source.get("source_type") != "MANUFACTURER":
                    errors.append("VERIFIED datasheet source must be a MANUFACTURER source")
            exact_mpn = decision.get("exact_mpn")
            if exact_mpn and not any(
                item.get("mpn") == exact_mpn and item.get("status") == "VERIFIED"
                for item in case.get("candidates", [])
            ):
                errors.append("VERIFIED requires a matching VERIFIED candidate record")
        return errors

    def list_cases(self, query: str | None = None, status: str | None = None) -> list[dict[str, Any]]:
        needle = (query or "").casefold().strip()
        result = []
        for case in self.cases.values():
            if status and case["status"].casefold() != status.casefold():
                continue
            searchable = " ".join([
                case.get("case_id", ""), case.get("title", ""),
                *(item.get("literal_transcription", "") for item in case.get("markings", [])),
                *(item.get("mpn", "") for item in case.get("candidates", [])),
                *(item.get("manufacturer", "") for item in case.get("candidates", [])),
            ]).casefold()
            if needle and needle not in searchable:
                continue
            decision = case.get("decision", {})
            result.append({
                "case_id": case["case_id"], "title": case["title"], "status": case["status"],
                "identity_status": decision.get("identity_status"),
                "exact_mpn": decision.get("exact_mpn"),
                "markings": [item.get("literal_transcription", "") for item in case.get("markings", []) if item.get("literal_transcription")],
            })
        return result

    def get_case(self, case_id: str) -> dict[str, Any] | None:
        return self.cases.get(case_id)
