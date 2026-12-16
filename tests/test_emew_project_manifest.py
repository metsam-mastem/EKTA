from __future__ import annotations

import json
from pathlib import Path

from ekta_runtime.android_forge import validate_manifest

ROOT = Path(__file__).resolve().parents[1]


def test_emew_manifest_conforms_to_jaf_schema():
    manifest_path = ROOT / "projects" / "emew-android-workstation" / "forge.project.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    errors = validate_manifest(manifest, ROOT / "schemas" / "android-forge-project.schema.json")
    assert errors == []


def test_emew_manifest_targets_android_and_native_engine():
    manifest_path = ROOT / "projects" / "emew-android-workstation" / "forge.project.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["engine"]["id"] == "android-native"
    assert manifest["android"]["min_sdk"] <= manifest["android"]["target_sdk"]
    assert manifest["android"]["compile_sdk"] >= manifest["android"]["target_sdk"]
    assert manifest["toolchain"]["java"] == "17"
