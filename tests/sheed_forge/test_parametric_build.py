import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BUILDER = ROOT / "tools" / "build_sheed_forge.py"
MANIFEST = ROOT / "projects" / "sheed-forge" / "manifests" / "sample-parametric-box.json"


def run_builder(manifest: Path, output_dir: Path):
    return subprocess.run(
        [sys.executable, str(BUILDER), "--manifest", str(manifest),
         "--output-dir", str(output_dir)],
        capture_output=True, text=True, timeout=180
    )


def test_parametric_box_exports_step_stl_and_report(tmp_path):
    result = run_builder(MANIFEST, tmp_path)
    assert result.returncode == 0, result.stderr
    job_dir = tmp_path / "sf-sample-box-0001"
    for filename in ("model.step", "model.stl", "report.json"):
        assert (job_dir / filename).is_file()
        assert (job_dir / filename).stat().st_size > 0
    report = json.loads((job_dir / "report.json").read_text(encoding="utf-8"))
    assert report["status"] == "PASS"
    assert report["geometry"]["solid_count"] == 1
    assert report["mesh"]["watertight"] is True


def test_builder_rejects_non_positive_dimensions(tmp_path):
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    data["parameters"]["width"] = 0
    bad_manifest = tmp_path / "bad-dimensions.json"
    bad_manifest.write_text(json.dumps(data), encoding="utf-8")
    result = run_builder(bad_manifest, tmp_path / "out")
    assert result.returncode != 0
    assert "positive" in result.stderr.lower()


def test_builder_rejects_unsupported_model_without_fallback(tmp_path):
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    data["geometry"]["model"] = "implicit_box_fallback"
    bad_manifest = tmp_path / "unsupported-model.json"
    bad_manifest.write_text(json.dumps(data), encoding="utf-8")
    result = run_builder(bad_manifest, tmp_path / "out")
    assert result.returncode != 0
    assert "unsupported model" in result.stderr.lower()
