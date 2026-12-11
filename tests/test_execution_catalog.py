from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


TOOL = Path(__file__).parents[1] / "tools" / "validate_execution_catalog.py"


def valid_entry(**overrides):
    entry = {
        "id": "EKTA-CAP-0001",
        "title": "Example capability",
        "domain": ["knowledge"],
        "status": "IMPLEMENTED",
        "implementation": "runtime/engine.py",
        "interface": {"kind": "python-module", "target": "engine"},
        "inputs": ["source"],
        "outputs": ["result"],
        "execution_mode": "read-only",
        "side_effects": [],
        "required_approval": False,
        "verification": {"status": "NOT RUN", "evidence": []},
    }
    entry.update(overrides)
    return entry


def write_fixture(tmp_path: Path, *, entries=None):
    (tmp_path / "runtime").mkdir()
    (tmp_path / "runtime" / "engine.py").write_text("# engine\\n", encoding="utf-8")
    payload = {
        "catalog_version": "0.1.0",
        "catalog_id": "EKTA-EXEC-CATALOG-0001",
        "entries": entries if entries is not None else [valid_entry()],
    }
    catalog = tmp_path / "execution-lab" / "execution-capabilities.json"
    catalog.parent.mkdir()
    catalog.write_text(json.dumps(payload), encoding="utf-8")
    schema_dir = tmp_path / "schemas"
    schema_dir.mkdir()
    schema_source = Path(__file__).parents[1] / "schemas" / "execution-capability-catalog.schema.json"
    schema_dir.joinpath(schema_source.name).write_text(schema_source.read_text(encoding="utf-8"), encoding="utf-8")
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


def test_duplicate_capability_ids_fail(tmp_path):
    entry = valid_entry()
    catalog = write_fixture(tmp_path, entries=[entry, entry])
    result = run_validator(tmp_path, catalog)
    assert result.returncode == 1
    assert "duplicate_id" in result.stdout


def test_missing_implementation_fails(tmp_path):
    entry = valid_entry(id="EKTA-CAP-0002", title="Missing", implementation="runtime/missing.py")
    catalog = write_fixture(tmp_path, entries=[entry])
    result = run_validator(tmp_path, catalog)
    assert result.returncode == 1
    assert "missing_implementation" in result.stdout


def test_path_traversal_fails(tmp_path):
    entry = valid_entry(id="EKTA-CAP-0003", title="Escape", implementation="../outside.py")
    catalog = write_fixture(tmp_path, entries=[entry])
    result = run_validator(tmp_path, catalog)
    assert result.returncode == 1
    assert "unsafe_path" in result.stdout


def test_json_schema_required_fields_are_enforced(tmp_path):
    entry = valid_entry()
    entry.pop("required_approval")
    catalog = write_fixture(tmp_path, entries=[entry])
    result = run_validator(tmp_path, catalog)
    assert result.returncode == 1
    assert "schema_validation" in result.stdout


def test_json_schema_rejects_unknown_fields(tmp_path):
    entry = valid_entry(unreviewed_execution_flag=True)
    catalog = write_fixture(tmp_path, entries=[entry])
    result = run_validator(tmp_path, catalog)
    assert result.returncode == 1
    assert "schema_validation" in result.stdout
