from __future__ import annotations

import copy
import json
import re
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "docs" / "LANGUAGE_SYSTEMS_ATLAS" / "schemas" / "language-system.schema.json"
EXAMPLE_PATH = ROOT / "docs" / "LANGUAGE_SYSTEMS_ATLAS" / "examples" / "language-system.example.json"
RESEARCH_REGISTER_PATH = ROOT / "docs" / "LANGUAGE_SYSTEMS_ATLAS" / "RESEARCH_REGISTER.md"


def _schema_and_example() -> tuple[dict, dict, Draft202012Validator]:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    example = json.loads(EXAMPLE_PATH.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    return schema, example, validator


def _errors(validator: Draft202012Validator, instance: dict) -> list:
    return list(validator.iter_errors(instance))


def test_language_system_example_conforms_to_schema() -> None:
    _, example, validator = _schema_and_example()
    assert _errors(validator, example) == []


def test_research_lead_reference_resolves_in_scoped_register() -> None:
    _, example, _ = _schema_and_example()
    register = RESEARCH_REGISTER_PATH.read_text(encoding="utf-8")
    declared = set(re.findall(r"^\\|\\s*(LSA-SRC-[0-9]{3})\\s*\\|", register, re.MULTILINE))
    refs = {item["research_lead_ref"] for item in example["provenance"]}
    assert refs
    assert refs.issubset(declared)


def test_invalid_bcp47_syntax_is_rejected() -> None:
    _, example, validator = _schema_and_example()
    invalid = copy.deepcopy(example)
    invalid["labels"][0]["language_tag"] = "en--US"
    assert _errors(validator, invalid)


def test_animal_communication_requires_taxon() -> None:
    _, example, validator = _schema_and_example()
    animal = copy.deepcopy(example)
    animal["system_kind"] = "animal_communication"
    assert _errors(validator, animal)
    animal["animal_taxon"] = "Canis lupus"
    assert _errors(validator, animal) == []


def test_formal_and_programming_languages_require_specification() -> None:
    _, example, validator = _schema_and_example()
    formal = copy.deepcopy(example)
    formal["system_kind"] = "programming_language"
    assert _errors(validator, formal)
    formal["formal_specification"] = "Example specification reference"
    assert _errors(validator, formal) == []


def test_empty_modality_list_is_rejected() -> None:
    _, example, validator = _schema_and_example()
    invalid = copy.deepcopy(example)
    invalid["modalities"] = []
    assert _errors(validator, invalid)


def test_unknown_fields_are_rejected() -> None:
    _, example, validator = _schema_and_example()
    invalid = copy.deepcopy(example)
    invalid["unreviewed_field"] = True
    assert _errors(validator, invalid)
