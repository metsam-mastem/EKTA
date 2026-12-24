from __future__ import annotations

import json
import re
import shutil
import subprocess
from html.parser import HTMLParser
from pathlib import Path

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "apps" / "hexa-workbench" / "index.html"
SCHEMA = ROOT / "projects" / "hexa-workbench" / "schemas" / "mount-manifest.schema.json"


class WorkbenchHTMLParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.scripts = 0
        self.script_parts = []
        self._in_script = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "script":
            self.scripts += 1
            self._in_script = True

    def handle_endtag(self, tag):
        if tag == "script":
            self._in_script = False

    def handle_data(self, data):
        if self._in_script:
            self.script_parts.append(data)


def test_mount_manifest_schema_and_sample_are_valid():
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    sample = {
        "schema_version": "1.0.0",
        "mounts": [{
            "mount_id": "external.reference.library",
            "label": "External reference library",
            "adapter": "LINUX_MOUNT",
            "required": False,
            "permission_mode": "READ_ONLY",
            "locator": {"root_alias": "REFERENCE_LIBRARY"},
            "health_policy": {
                "check_on_start": True,
                "startup_timeout_ms": 1500,
                "check_interval_seconds": 300
            },
            "recovery_policy": "REQUIRE_USER_RECONNECT"
        }]
    }
    Draft202012Validator(schema).validate(sample)


def test_mount_manifest_rejects_unscoped_secrets_and_unknown_fields():
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    sample = {
        "schema_version": "1.0.0",
        "mounts": [{
            "mount_id": "local.docs",
            "label": "Docs",
            "adapter": "BROWSER_DIRECTORY_HANDLE",
            "required": False,
            "permission_mode": "READ_ONLY",
            "locator": {"browser_handle_key": "browser-handle-01"},
            "health_policy": {
                "check_on_start": True,
                "startup_timeout_ms": 1000,
                "check_interval_seconds": 60
            },
            "api_token": "must-not-be-here"
        }]
    }
    errors = list(Draft202012Validator(schema).iter_errors(sample))
    assert errors


def test_browser_workbench_is_self_contained_and_resource_optional():
    parser = WorkbenchHTMLParser()
    parser.feed(APP.read_text(encoding="utf-8"))
    assert parser.scripts == 1
    assert {"globalTitle", "globalDetail", "resources", "refreshBtn", "addBtn"}.issubset(parser.ids)
    script = "\n".join(parser.script_parts)
    assert "indexedDB" in script
    assert "showDirectoryPicker" in script
    assert "PERMISSION_REQUIRED" in script
    assert "OFFLINE" in script
    html = APP.read_text(encoding="utf-8")
    assert 'lang="fa" dir="rtl"' in html
    assert "بدون اتصال منبع" in html
    assert not re.search(r'<script[^>]+src=["\']https?://', html, re.I)


def test_inline_javascript_passes_node_syntax_check_when_node_is_available(tmp_path):
    node = shutil.which("node")
    if not node:
        return
    parser = WorkbenchHTMLParser()
    parser.feed(APP.read_text(encoding="utf-8"))
    script = "\n".join(parser.script_parts)
    script_path = tmp_path / "hexa-workbench.js"
    script_path.write_text(script, encoding="utf-8")
    subprocess.run([node, "--check", str(script_path)], check=True, capture_output=True, text=True)
