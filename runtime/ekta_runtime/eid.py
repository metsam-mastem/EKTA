"""Read-only EID case repository with schema and referential-integrity checks."""
from __future__ import annotations

import copy
import json
from copy import deepcopy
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
        resolved_eid_root = eid_root.resolve()
        self.case_root = eid_root / "cases"
        self.schema_root = eid_root / "schemas"
        self.schema_path = self.schema_root / "eid-case.schema.json"

        resolved_schema_root = self.schema_root.resolve()
        if not resolved_schema_root.is_relative_to(resolved_eid_root) or not resolved_schema_root.is_dir():
            raise EIDDataError("EID schema directory is missing or escapes the EID data root")
        try:
            resolved_schema_path = self.schema_path.resolve(strict=True)
            if not resolved_schema_path.is_relative_to(resolved_schema_root) or not resolved_schema_path.is_file():
                raise EIDDataError("EID case schema path escapes the schema directory")
            self.schema = json.loads(resolved_schema_path.read_text(encoding="utf-8"))
            jsonschema.Draft202012Validator.check_schema(self.schema)
        except EIDDataError:
            raise
        except (OSError, UnicodeDecodeError, json.JSONDecodeError, jsonschema.SchemaError) as exc:
            raise EIDDataError(f"Unable to load valid EID case schema: {exc}") from exc

        self.schema_registry: dict[str, dict[str, Any]] = {}
        for schema_file in sorted(self.schema_root.glob("eid-*.schema.json")):
            try:
                resolved_schema_file = schema_file.resolve(strict=True)
                if not resolved_schema_file.is_relative_to(resolved_schema_root) or not resolved_schema_file.is_file():
                    raise EIDDataError(f"EID schema path escapes schema directory: {schema_file}")
                schema_value = json.loads(resolved_schema_file.read_text(encoding="utf-8"))
                jsonschema.Draft202012Validator.check_schema(schema_value)
            except EIDDataError:
                raise
            except (OSError, UnicodeDecodeError, json.JSONDecodeError, jsonschema.SchemaError) as exc:
                raise EIDDataError(f"Invalid EID schema {schema_file}: {exc}") from exc
            self.schema_registry[schema_file.stem] = schema_value
        if "eid-case.schema" not in self.schema_registry:
            raise EIDDataError("EID case schema is missing")

        self.validator = jsonschema.Draft202012Validator(
            self.schema, format_checker=jsonschema.FormatChecker()
        )
        self.taxonomy_root = eid_root / "taxonomy"
        resolved_taxonomy_root = self.taxonomy_root.resolve()
        if not resolved_taxonomy_root.is_relative_to(resolved_eid_root) or not resolved_taxonomy_root.is_dir():
            raise EIDDataError("EID taxonomy directory is missing or escapes the EID data root")
        self.component_taxonomy = self._load_yaml(self.taxonomy_root / "component-classes.yml")
        self.package_taxonomy = self._load_yaml(self.taxonomy_root / "package-families.yml")
        taxonomy_errors = self.validate_taxonomies()
        if taxonomy_errors:
            raise EIDDataError("EID taxonomy invalid: " + "; ".join(taxonomy_errors))

        resolved_case_root = self.case_root.resolve()
        if not resolved_case_root.is_relative_to(resolved_eid_root) or not resolved_case_root.is_dir():
            raise EIDDataError("EID case directory is missing or escapes the EID data root")
        self.cases: dict[str, dict[str, Any]] = {}
        for path in sorted(self.case_root.glob("*.json")):
            try:
                resolved_case = path.resolve(strict=True)
                if not resolved_case.is_relative_to(resolved_case_root) or not resolved_case.is_file():
                    raise EIDDataError(f"{path}: case path escapes the EID cases directory")
                record = json.loads(resolved_case.read_text(encoding="utf-8"))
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

    def _load_yaml(self, path: Path) -> dict[str, Any]:
        try:
            resolved_eid_root = (self.root / "encyclopedia" / "electronics" / "eid").resolve()
            resolved_taxonomy_root = self.taxonomy_root.resolve()
            resolved_path = path.resolve(strict=True)
            if (
                not resolved_taxonomy_root.is_relative_to(resolved_eid_root)
                or not resolved_path.is_relative_to(resolved_taxonomy_root)
                or not resolved_path.is_file()
            ):
                raise EIDDataError(f"EID taxonomy path escapes taxonomy directory: {path}")
            value = yaml.safe_load(resolved_path.read_text(encoding="utf-8"))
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
        for item in classes:
            if not isinstance(item, dict):
                errors.append("component taxonomy entries must be mappings")
                continue
            if not item.get("id") or not item.get("label"):
                errors.append("component taxonomy entries require id and label")
            parent = item.get("parent_id")
            if parent is not None and parent not in known:
                errors.append(f"component class {item.get('id')} references unknown parent {parent}")
        parent_map = {
            item.get("id"): item.get("parent_id")
            for item in classes if isinstance(item, dict) and isinstance(item.get("id"), str)
        }
        for class_id in parent_map:
            visited: set[str] = set()
            cursor: str | None = class_id
            while cursor is not None and cursor in parent_map:
                if cursor in visited:
                    errors.append(f"component taxonomy contains parent cycle at {cursor}")
                    break
                visited.add(cursor)
                cursor = parent_map[cursor]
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
            literal = marking.get("literal_transcription", "")
            positions = [item.get("position") for item in self._records(marking.get("character_assessments", []))]
            if len(positions) != len(set(positions)):
                errors.append(f"marking {marking.get('marking_id')} has duplicate character positions")
            for character in self._records(marking.get("character_assessments", [])):
                position = character.get("position")
                observed = character.get("observed")
                if isinstance(position, int) and isinstance(literal, str) and literal and position > len(literal):
                    errors.append(f"marking {marking.get('marking_id')} character position exceeds literal transcription")
                elif isinstance(position, int) and isinstance(literal, str) and literal and position >= 1 and observed != literal[position - 1]:
                    errors.append(f"marking {marking.get('marking_id')} character assessment conflicts with literal transcription at position {position}")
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
        record = self.cases.get(case_id)
        return copy.deepcopy(record) if record is not None else None
