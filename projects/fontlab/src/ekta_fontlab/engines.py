"""Safe, optional adapters for external font build and QA engines.

The adapters never invoke a shell, install fonts, or modify source files.
"""
from __future__ import annotations

import hashlib
import importlib.metadata
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

BUILD_FORMATS = {"ttf", "otf", "variable"}


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _fontmake_version() -> str | None:
    try:
        return importlib.metadata.version("fontmake")
    except importlib.metadata.PackageNotFoundError:
        return None


def build_with_fontmake(
    source: Path,
    output_dir: Path,
    output_format: str = "ttf",
    timeout_seconds: int = 600,
) -> dict[str, Any]:
    """Compile a UFO or Designspace source and return a provenance record."""
    source = source.expanduser().resolve()
    output_dir = output_dir.expanduser().resolve()
    if not source.exists():
        raise FileNotFoundError(f"Font source does not exist: {source}")
    if not ((source.is_dir() and source.suffix.lower() == ".ufo")
            or (source.is_file() and source.suffix.lower() == ".designspace")):
        raise ValueError("Source must be a .ufo directory or .designspace file")
    if output_format not in BUILD_FORMATS:
        raise ValueError(f"Unsupported output format: {output_format}")
    if timeout_seconds < 1:
        raise ValueError("timeout_seconds must be positive")
    if source.is_dir() and (output_dir == source or source in output_dir.parents):
        raise ValueError("Output directory must not be inside the UFO source")

    output_dir.mkdir(parents=True, exist_ok=True)
    command = [
        sys.executable, "-m", "fontmake", str(source),
        "-o", output_format, "--output-dir", str(output_dir),
    ]
    try:
        completed = subprocess.run(
            command, capture_output=True, text=True, timeout=timeout_seconds,
            check=False,
        )
        return_code = completed.returncode
        stdout, stderr = completed.stdout, completed.stderr
        error = None
    except subprocess.TimeoutExpired as exc:
        return_code = None
        stdout = exc.stdout.decode(errors="replace") if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode(errors="replace") if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        error = f"fontmake timed out after {timeout_seconds} seconds"

    suffix = ".otf" if output_format == "otf" else ".ttf"
    artifacts = []
    if return_code == 0:
        for path in sorted(output_dir.rglob(f"*{suffix}")):
            if path.is_file() and not path.is_symlink():
                artifacts.append({
                    "path": str(path),
                    "size_bytes": path.stat().st_size,
                    "sha256": _sha256(path),
                })
    success = return_code == 0 and bool(artifacts)
    if return_code == 0 and not artifacts:
        error = f"fontmake exited successfully but produced no {suffix} artifacts"
    return {
        "engine": "fontmake",
        "engine_version": _fontmake_version(),
        "source": str(source),
        "output_dir": str(output_dir),
        "output_format": output_format,
        "command": command,
        "return_code": return_code,
        "success": success,
        "error": error,
        "stdout": stdout,
        "stderr": stderr,
        "artifacts": artifacts,
    }


def run_fontbakery(
    font_path: Path,
    profile: str = "universal",
    timeout_seconds: int = 300,
) -> dict[str, Any]:
    """Run FontBakery's selected profile against one local font binary."""
    font_path = font_path.expanduser().resolve()
    if not font_path.is_file():
        raise FileNotFoundError(f"Font file does not exist: {font_path}")
    if font_path.suffix.lower() not in {".ttf", ".otf"}:
        raise ValueError("FontBakery adapter currently accepts .ttf and .otf files")
    if profile not in {"universal", "googlefonts"}:
        raise ValueError(f"Unsupported FontBakery profile: {profile}")
    if timeout_seconds < 1:
        raise ValueError("timeout_seconds must be positive")
    executable = shutil.which("fontbakery")
    if not executable:
        return {
            "engine": "fontbakery", "success": False, "return_code": None,
            "error": "fontbakery executable not found; install the optional QA tools",
            "stdout": "", "stderr": "",
        }
    command = [executable, f"check-{profile}", str(font_path)]
    try:
        completed = subprocess.run(
            command, capture_output=True, text=True, timeout=timeout_seconds,
            check=False,
        )
        return {
            "engine": "fontbakery",
            "engine_version": None,
            "font": str(font_path),
            "profile": profile,
            "command": command,
            "return_code": completed.returncode,
            "success": completed.returncode == 0,
            "error": None,
            "stdout": completed.stdout,
            "stderr": completed.stderr,
        }
    except subprocess.TimeoutExpired:
        return {
            "engine": "fontbakery", "success": False, "return_code": None,
            "error": f"fontbakery timed out after {timeout_seconds} seconds",
            "stdout": "", "stderr": "",
        }


def run_fontforge(
    source: Path,
    output: Path,
    timeout_seconds: int = 300,
) -> dict[str, Any]:
    """Convert a local font using FontForge's CLI without invoking a shell."""
    source = source.expanduser().resolve()
    output = output.expanduser().resolve()
    if not source.is_file():
        raise FileNotFoundError(f"FontForge source does not exist: {source}")
    if source == output:
        raise ValueError("FontForge output must not overwrite the source")
    if timeout_seconds < 1:
        raise ValueError("timeout_seconds must be positive")
    executable = shutil.which("fontforge")
    if not executable:
        return {
            "engine": "fontforge", "success": False, "return_code": None,
            "error": "fontforge executable not found; install FontForge separately",
            "stdout": "", "stderr": "",
        }
    output.parent.mkdir(parents=True, exist_ok=True)
    script = "Open($1); Generate($2); Close();"
    command = [executable, "-lang=ff", "-c", script, str(source), str(output)]
    try:
        completed = subprocess.run(
            command, capture_output=True, text=True, timeout=timeout_seconds, check=False
        )
        success = completed.returncode == 0 and output.is_file() and output.stat().st_size > 0
        return {
            "engine": "fontforge", "command": command,
            "return_code": completed.returncode, "success": success,
            "output": str(output), "stdout": completed.stdout,
            "stderr": completed.stderr,
            "error": None if success else "FontForge failed or produced no output",
        }
    except subprocess.TimeoutExpired:
        return {
            "engine": "fontforge", "success": False, "return_code": None,
            "error": f"fontforge timed out after {timeout_seconds} seconds",
            "stdout": "", "stderr": "",
        }
