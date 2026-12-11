from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


TOOL = Path(__file__).parents[1] / "tools" / "validate_processing_engine_implementations.py"


def write_fixture(tmp_path: Path, *, engines=None):
    (tmp_path / "schemas").mkdir()
    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "type": "object",
        "required": ["engine_id", "name", "version", "description", "domains", "inputs", "outputs",
                     "execution_mode", "maturity", "implementation", "risk_class"],
        "properties": {
            "engine_id": {"type": "string"},
            "name": {"type": "string"},
            "version": {"type": "string"},
            "description": {"type": "string"},
            "domains": {"type": "array"},
            "inputs": {"type": "array"},
            "outputs": {"type": "array"},
            "execution_mode": {"type": "string"},
            "maturity": {"enum": ["PROPOSED", "PARTIAL", "IMPLEMENTED", "VERIFIED", "BLOCKED", "DEPRECATED"]},
            "implementation": {
                "type": "object",
                "required": ["status", "modules"],
                "properties": {
                    "status": {"enum": ["NOT_IMPLEMENTED", "PARTIAL", "IMPLEMENTED"]},
                    "modules": {"type": "array", "items": {"type": "string"}},
                },
            },
            "risk_class": {"type": "string"},
        },
    }
    (tmp_path / "schemas" / "processing-engine.schema.json").write_text(json.dumps(schema), encoding="utf-8")
    (tmp_path / "orchestration").mkdir()
    (tmp_path / "runtime").mkdir()
    (tmp_path / "runtime" / "engine.py").write_text("# engine\n", encoding="utf-8")
    entry = {
        "engine_id": "EKTA-ENG-TEST",
        "name": "Test Engine",
        "version": "0.1.0",
        "description": "A test engine declaration.",
        "domains": ["test"],
        "inputs": [],
        "outputs": [],
        "execution_mode": "deterministic",
        "maturity": "PARTIAL",
        "implementation": {"status": "PARTIAL", "modules": ["runtime/engine.py"]},
        "risk_class": "LOW",
    }
    catalog = {"catalog_version": "0.1.0", "engines": engines if engines is not None else [entry]}
    (tmp_path / "orchestration" / "processing-engines.yml").write_text(
        __import__("yaml").safe_dump(catalog), encoding="utf-8"
    )
    return entry


def run_validator(root: Path):
    return subprocess.run(
        [sys.executable, str(TOOL), "--root", str(root)],
        capture_output=True, text=True, check=False,
    )


def test_valid_engine_implementation_mapping_passes(tmp_path):
    write_fixture(tmp_path)
    result = run_validator(tmp_path)
    assert result.returncode == 0
    assert json.loads(result.stdout)["status"] == "PASS"


def test_missing_declared_module_fails(tmp_path):
    entry = write_fixture(tmp_path)
    entry["implementation"]["modules"] = ["runtime/missing.py"]
    (tmp_path / "orchestration" / "processing-engines.yml").write_text(
        __import__("yaml").safe_dump({"catalog_version": "0.1.0", "engines": [entry]}), encoding="utf-8"
    )
    result = run_validator(tmp_path)
    assert result.returncode == 1
    assert "missing_module" in result.stdout


def test_path_traversal_in_module_mapping_fails(tmp_path):
    entry = write_fixture(tmp_path)
    entry["implementation"]["modules"] = ["../outside.py"]
    (tmp_path / "orchestration" / "processing-engines.yml").write_text(
        __import__("yaml").safe_dump({"catalog_version": "0.1.0", "engines": [entry]}), encoding="utf-8"
    )
    result = run_validator(tmp_path)
    assert result.returncode == 1
    assert "unsafe_module_path" in result.stdout


def test_implemented_engine_requires_module_mapping(tmp_path):
    entry = write_fixture(tmp_path)
    entry["implementation"] = {"status": "IMPLEMENTED", "modules": []}
    (tmp_path / "orchestration" / "processing-engines.yml").write_text(
        __import__("yaml").safe_dump({"catalog_version": "0.1.0", "engines": [entry]}), encoding="utf-8"
    )
    result = run_validator(tmp_path)
    assert result.returncode == 1
    assert "missing_implementation_mapping" in result.stdout


def test_not_implemented_engine_must_not_claim_modules(tmp_path):
    entry = write_fixture(tmp_path)
    entry["implementation"] = {"status": "NOT_IMPLEMENTED", "modules": ["runtime/engine.py"]}
    (tmp_path / "orchestration" / "processing-engines.yml").write_text(
        __import__("yaml").safe_dump({"catalog_version": "0.1.0", "engines": [entry]}), encoding="utf-8"
    )
    result = run_validator(tmp_path)
    assert result.returncode == 1
    assert "status_module_conflict" in result.stdout
