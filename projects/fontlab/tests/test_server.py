from __future__ import annotations

import json
import threading
from http.server import ThreadingHTTPServer
from pathlib import Path
from urllib.request import urlopen

import pytest

from ekta_fontlab.server import create_handler, serve


def test_server_api_health_and_inventory(tmp_path):
    (tmp_path / "demo.ttf").write_bytes(b"fixture")
    server = ThreadingHTTPServer(("127.0.0.1", 0), create_handler(tmp_path))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        base = f"http://127.0.0.1:{server.server_port}"
        with urlopen(base + "/api/health") as response:
            health = json.load(response)
        assert health["ok"] is True
        with urlopen(base + "/api/inventory?path=.") as response:
            inventory = json.load(response)
        assert inventory["count"] == 1
        assert inventory["records"][0]["filename"] == "demo.ttf"
        with urlopen(base + "/") as response:
            assert b"EKTA FontLab" in response.read()
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)


def test_server_rejects_path_escape(tmp_path):
    server = ThreadingHTTPServer(("127.0.0.1", 0), create_handler(tmp_path))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        url = f"http://127.0.0.1:{server.server_port}/api/inventory?path=.."
        with pytest.raises(Exception):
            urlopen(url)
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)


def test_server_refuses_non_loopback_bind(tmp_path):
    with pytest.raises(ValueError, match="loopback"):
        serve(tmp_path, "0.0.0.0", 8765)

def test_server_rejects_symlink_inside_workspace(tmp_path):
    outside = tmp_path.parent / (tmp_path.name + "-outside")
    outside.mkdir()
    (outside / "secret.ttf").write_bytes(b"not-a-real-font")
    link = tmp_path / "linked"
    try:
        link.symlink_to(outside, target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("symlink creation is not permitted on this platform")
    server = ThreadingHTTPServer(("127.0.0.1", 0), create_handler(tmp_path))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        url = f"http://127.0.0.1:{server.server_port}/api/inventory?path=linked"
        with pytest.raises(Exception):
            urlopen(url)
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)
        import shutil
        shutil.rmtree(outside, ignore_errors=True)
