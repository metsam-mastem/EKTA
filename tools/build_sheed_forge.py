#!/usr/bin/env python3
"""Build the supported deterministic SHEED-FORGE parametric box vertical slice."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from importlib.metadata import version
import sys
from pathlib import Path

from jsonschema import Draft202012Validator
from build123d import Align, Box, BuildPart, export_step, export_stl
import trimesh

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "sheed-forge-job.schema.json"
UNIT_TO_MM = {"mm": 1.0, "cm": 10.0, "m": 1000.0, "in": 25.4}
SUPPORTED_OUTPUTS = {"step", "stl"}


class BuildError(ValueError):
    """Raised when a job is valid JSON but unsupported or geometrically invalid."""


def load_and_validate_manifest(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise BuildError(f"cannot read manifest/schema: {exc}") from exc
    errors = sorted(Draft202012Validator(schema).iter_errors(data),
                    key=lambda error: list(map(str, error.absolute_path)))
    if errors:
        details = "; ".join(
            f"{'.'.join(map(str, error.absolute_path)) or '$'}: {error.message}"
            for error in errors
        )
        raise BuildError(f"manifest schema validation failed: {details}")
    return data


def positive_dimension(parameters: dict, key: str, scale: float) -> float:
    value = parameters.get(key)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise BuildError(f"parameter '{key}' must be a positive finite number")
    result = float(value) * scale
    if not math.isfinite(result) or result <= 0:
        raise BuildError(f"parameter '{key}' must be positive and finite")
    return result


def build_job(manifest: dict, output_root: Path, manifest_path: Path) -> dict:
    geometry = manifest["geometry"]
    if geometry["engine"] != "build123d" or geometry["representation"] != "brep":
        raise BuildError("this vertical slice supports only build123d with brep representation")
    if geometry["origin"] != "bottom_center":
        raise BuildError(f"unsupported origin: {geometry['origin']}")
    if geometry["model"] != "parametric_box":
        raise BuildError(f"unsupported model: {geometry['model']}")
    outputs = set(manifest["outputs"])
    unsupported = outputs - SUPPORTED_OUTPUTS
    if unsupported:
        raise BuildError(f"unsupported outputs: {', '.join(sorted(unsupported))}")

    scale = UNIT_TO_MM[geometry["units"]]
    width = positive_dimension(manifest["parameters"], "width", scale)
    depth = positive_dimension(manifest["parameters"], "depth", scale)
    height = positive_dimension(manifest["parameters"], "height", scale)
    job_dir = output_root / manifest["job_id"]
    job_dir.mkdir(parents=True, exist_ok=True)

    with BuildPart() as builder:
        Box(width, depth, height,
            align=(Align.CENTER, Align.CENTER, Align.MIN))
    shape = builder.part
    if shape is None:
        raise BuildError("CAD engine returned no shape")
    solids = shape.solids()
    if manifest["validation"]["require_solid"] and len(solids) != 1:
        raise BuildError(f"expected exactly one solid; got {len(solids)}")
    if not solids or not math.isfinite(float(shape.volume)) or shape.volume <= 0:
        raise BuildError("generated geometry has no positive finite volume")

    bbox = shape.bounding_box()
    measured = [float(bbox.size.X), float(bbox.size.Y), float(bbox.size.Z)]
    expected = [width, depth, height]
    if any(not math.isclose(a, b, rel_tol=1e-7, abs_tol=1e-7)
           for a, b in zip(measured, expected)):
        raise BuildError(f"bounding-box mismatch: expected {expected}, got {measured}")

    files = {}
    if "step" in outputs:
        path = job_dir / "model.step"
        if not export_step(shape, str(path)):
            raise BuildError("STEP export reported failure")
        files["step"] = path.name
    mesh_report = None
    if "stl" in outputs:
        path = job_dir / "model.stl"
        if not export_stl(shape, str(path), tolerance=0.05, angular_tolerance=0.1):
            raise BuildError("STL export reported failure")
        mesh = trimesh.load(str(path), force="mesh", process=True)
        watertight = bool(mesh.is_watertight)
        triangle_count = int(len(mesh.faces))
        limit = manifest["validation"]["max_triangles"]
        if manifest["validation"]["require_watertight_mesh"] and not watertight:
            raise BuildError("exported STL is not watertight")
        if triangle_count > limit:
            raise BuildError(f"triangle count {triangle_count} exceeds limit {limit}")
        files["stl"] = path.name
        mesh_report = {
            "watertight": watertight,
            "triangle_count": triangle_count,
            "bounds_mm": [float(v) for v in mesh.bounds.reshape(-1)],
        }

    report = {
        "report_version": "1.0.0",
        "job_id": manifest["job_id"],
        "status": "PASS",
        "engine": {"name": "build123d", "version": version("build123d")},
        "geometry": {
            "model": geometry["model"],
            "units": "mm",
            "dimensions_mm": {"width": width, "depth": depth, "height": height},
            "bounds_mm": [float(bbox.min.X), float(bbox.min.Y), float(bbox.min.Z),\n                          float(bbox.max.X), float(bbox.max.Y), float(bbox.max.Z)],
            "volume_mm3": float(shape.volume),
            "solid_count": len(solids),
        },
        "mesh": mesh_report,
        "outputs": files,
        "provenance": {**manifest.get("provenance", {}),
                       "manifest_sha256": hashlib.sha256(manifest_path.read_bytes()).hexdigest()},
    }
    (job_dir / "report.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    try:
        manifest = load_and_validate_manifest(args.manifest)
        report = build_job(manifest, args.output_dir, args.manifest)
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print(json.dumps({"status": report["status"], "job_id": report["job_id"],
                      "outputs": report["outputs"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
