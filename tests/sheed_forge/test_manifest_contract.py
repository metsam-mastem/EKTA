import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
VALIDATOR = ROOT / "tools" / "validate_sheed_forge_manifest.py"
MANIFEST = ROOT / "projects" / "sheed-forge" / "manifests" / "sample-parametric-box.json"

def test_sample_manifest_is_valid():
    result = subprocess.run(
        [sys.executable, str(VALIDATOR), "--manifest", str(MANIFEST)],
        capture_output=True, text=True
    )
    assert result.returncode == 0, result.stderr

def test_sample_manifest_has_explicit_units_and_engine():
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert data["geometry"]["units"] == "mm"
    assert data["geometry"]["engine"] == "build123d"
