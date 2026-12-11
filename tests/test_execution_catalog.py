from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


TOOL = Path(__file__).parents[1] / "tools" / "validate_execution_catalog.py"


def write_fixture(tmp_path: Path, *, entries=None):
    (tmp_path / "runtime").mkdir()
    (tmp_path / "runtime" / "engine.py").write_text("# engine\n", encoding="utf-8")
    payload = {
        "catalog_version": "0.1.0",
        "catalog_id": "EKTA-EXEC-CATALOG-0001",
        "entries": entries if entries is not None else [{
            "id": "EKTA-CAP-0001",
            "title": "Example engine",
            "status": "IMPLEMENTED",
            "implementation": "runtime/engine.py",
            "interface": {"kind": "python-module", "target": "engine"},
            "verification": {"status": "NOT_RUN", "evidence": []},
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


def test_duplicate_capability_ids_fail(tmp_path):
    entry = {
        "id": "EKTA-CAP-0001", "title": "Engine", "status": "IMPLEMENTED",
        "implementation": "runtime/engine.py",
        "interface": {"kind": "python-module", "target": "engine"},
        "verification": {"status": "NOT_RUN", "evidence": []},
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
