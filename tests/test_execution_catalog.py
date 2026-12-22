from __future__ import annotations

import json
import subprocess
import sys
import shutil
import shutil
from pathlib import Path

from jsonschema import Draft202012Validator


TOOL = Path(__file__).parents[1] / "tools" / "validate_execution_catalog.py"


def write_fixture(tmp_path: Path, *, entries=None):
    (tmp_path / "runtime").mkdir()
    (tmp_path / "runtime" / "engine.py").write_text("# engine\n", encoding="utf-8")
    repo_root = Path(__file__).parents[1]
    shutil.copytree(repo_root / "taxonomy", tmp_path / "taxonomy")
    (tmp_path / "schemas").mkdir()
    shutil.copy2(repo_root / "schemas" / "execution-capability-catalog.schema.json", tmp_path / "schemas" / "execution-capability-catalog.schema.json")
    payload = {
        "$schema": "../schemas/execution-capability-catalog.schema.json",
        "catalog_version": "0.1.0",
        "catalog_id": "EKTA-EXEC-CATALOG-0001",
        "entries": entries if entries is not None else [{
            "id": "EKTA-CAP-0001",
            "title": "Example engine",
            "canonical_domain_ids": ["software-engineering"],
            "canonical_territory_ids": ["software-engineering"],
            "mapping_status": "MAPPED",
            "unmapped_scope": [],
            "status": "IMPLEMENTED",
            "implementation": "runtime/engine.py",
            "interface": {"kind": "python-module", "target": "engine"},
            "inputs": ["example input"],
            "outputs": ["example output"],
            "execution_mode": "read-only",
            "side_effects": [],
            "required_approval": False,
            "verification": {"status": "NOT RUN", "evidence": []},
        }],
    }
    catalog = tmp_path / "execution-lab" / "execution-capabilities.json"
    catalog.parent.mkdir()
    catalog.write_text(json.dumps(payload), encoding="utf-8")
    return catalog


def run_validator(root: Path, catalog: Path):
    return subprocess.run(
        [sys.executable, str(TOOL), "--root", str(root), "--catalog", str(catalog.relative_to(root))],
        capture_output=True, text=True, check=False,
    )


def test_valid_catalog_passes(tmp_path):
    catalog = write_fixture(tmp_path)
    result = run_validator(tmp_path, catalog)
    assert result.returncode == 0
    assert json.loads(result.stdout)["status"] == "PASS"



def test_catalog_is_valid_against_published_schema(tmp_path):
    catalog = write_fixture(tmp_path)
    schema = json.loads((tmp_path / "schemas" / "execution-capability-catalog.schema.json").read_text())
    payload = json.loads(catalog.read_text())
    validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
    assert list(validator.iter_errors(payload)) == []


def test_validator_rejects_unknown_canonical_domain(tmp_path):
    catalog = write_fixture(tmp_path)
    payload = json.loads(catalog.read_text())
    payload["entries"][0]["canonical_domain_ids"] = ["not-a-canonical-domain"]
    catalog = tmp_path / "execution-lab" / "execution-capabilities.json"
    catalog.write_text(json.dumps(payload), encoding="utf-8")
    result = run_validator(tmp_path, catalog)
    assert result.returncode == 1
    assert "unknown_canonical_domain" in result.stdout


def test_validator_rejects_side_effects_without_approval(tmp_path):
    catalog = write_fixture(tmp_path)
    payload = json.loads(catalog.read_text())
    payload["entries"][0]["side_effects"] = ["writes a file"]
    payload["entries"][0]["required_approval"] = False
    catalog.write_text(json.dumps(payload), encoding="utf-8")
    result = run_validator(tmp_path, catalog)
    assert result.returncode == 1
    assert "approval_required_for_side_effects" in result.stdout


def test_validator_rejects_schema_missing_required_fields(tmp_path):
    catalog = write_fixture(tmp_path)
    payload = json.loads(catalog.read_text())
    del payload["entries"][0]["inputs"]
    catalog.write_text(json.dumps(payload), encoding="utf-8")
    result = run_validator(tmp_path, catalog)
    assert result.returncode == 1
    assert "schema_validation" in result.stdout



def test_unmapped_capability_requires_explicit_scope_and_no_taxonomy_ids(tmp_path):
    catalog = write_fixture(tmp_path)
    payload = json.loads(catalog.read_text())
    entry = payload["entries"][0]
    entry["canonical_domain_ids"] = []
    entry["canonical_territory_ids"] = []
    entry["mapping_status"] = "UNMAPPED"
    entry["unmapped_scope"] = ["No canonical taxonomy mapping exists yet"]
    catalog.write_text(json.dumps(payload), encoding="utf-8")
    schema = json.loads((tmp_path / "schemas" / "execution-capability-catalog.schema.json").read_text())
    validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
    assert list(validator.iter_errors(payload)) == []
    result = run_validator(tmp_path, catalog)
    assert result.returncode == 0


def test_duplicate_capability_ids_fail(tmp_path):
    entry = {
        "id": "EKTA-CAP-0001", "title": "Engine",
        "canonical_domain_ids": ["software-engineering"],
        "canonical_territory_ids": ["software-engineering"],
        "mapping_status": "MAPPED", "status": "IMPLEMENTED",
        "implementation": "runtime/engine.py",
        "interface": {"kind": "python-module", "target": "engine"},
        "inputs": ["input"], "outputs": ["output"],
        "execution_mode": "read-only", "side_effects": [],
        "required_approval": False,
        "verification": {"status": "NOT RUN", "evidence": []},
    }
    catalog = write_fixture(tmp_path, entries=[entry, entry])
    result = run_validator(tmp_path, catalog)
    assert result.returncode == 1
    assert "duplicate_id" in result.stdout


def test_missing_implementation_fails(tmp_path):
    entry = {
        "id": "EKTA-CAP-0002", "title": "Missing", "status": "IMPLEMENTED",
        "implementation": "runtime/missing.py",
        "interface": {"kind": "python-module", "target": "missing"},
        "verification": {"status": "NOT_RUN", "evidence": []},
    }
    catalog = write_fixture(tmp_path, entries=[entry])
    result = run_validator(tmp_path, catalog)
    assert result.returncode == 1
    assert "missing_implementation" in result.stdout


def test_path_traversal_fails(tmp_path):
    entry = {
        "id": "EKTA-CAP-0003", "title": "Escape", "status": "IMPLEMENTED",
        "implementation": "../outside.py",
        "interface": {"kind": "python-module", "target": "outside"},
        "verification": {"status": "NOT_RUN", "evidence": []},
    }
    catalog = write_fixture(tmp_path, entries=[entry])
    result = run_validator(tmp_path, catalog)
    assert result.returncode == 1
    assert "unsafe_path" in result.stdout
