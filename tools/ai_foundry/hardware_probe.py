#!/usr/bin/env python3
"""Best-effort, standard-library-only EKTA host hardware inventory."""
from __future__ import annotations
import argparse, json, os, platform, shutil, subprocess, sys
from pathlib import Path


def command_output(argv: list[str], timeout: int = 8) -> str | None:
    if not shutil.which(argv[0]):
        return None
    try:
        p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, check=False)
        return (p.stdout or p.stderr).strip() or None
    except (OSError, subprocess.TimeoutExpired):
        return None


def memory_info() -> dict:
    result = {"total_bytes": None, "available_bytes": None, "source": None}
    if sys.platform.startswith("linux"):
        try:
            values = {}
            for line in Path("/proc/meminfo").read_text().splitlines():
                key, raw = line.split(":", 1)
                values[key] = int(raw.strip().split()[0]) * 1024
            result.update(total_bytes=values.get("MemTotal"), available_bytes=values.get("MemAvailable"), source="/proc/meminfo")
        except (OSError, ValueError, IndexError):
            pass
    elif sys.platform == "win32":
        raw = command_output(["powershell", "-NoProfile", "-Command", "(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory"])
        if raw and raw.isdigit():
            result.update(total_bytes=int(raw), source="Win32_ComputerSystem")
    elif sys.platform == "darwin":
        raw = command_output(["sysctl", "-n", "hw.memsize"])
        if raw and raw.isdigit():
            result.update(total_bytes=int(raw), source="sysctl")
    return result


def cpu_info() -> dict:
    return {
        "processor": platform.processor() or None,
        "machine": platform.machine() or None,
        "logical_cores": os.cpu_count(),
        "physical_cores": None,
        "model_details": command_output(["lscpu"]) if sys.platform.startswith("linux") else None,
    }


def gpu_info() -> dict:
    nvidia = command_output(["nvidia-smi", "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader"])
    if nvidia:
        return {"detected": True, "vendor_hint": "NVIDIA", "details": nvidia, "source": "nvidia-smi"}
    if sys.platform.startswith("linux"):
        lspci = command_output(["lspci", "-nn"])
        if lspci:
            lines = [x for x in lspci.splitlines() if any(k in x.lower() for k in ("vga", "3d controller", "display controller"))]
            return {"detected": bool(lines), "vendor_hint": None, "details": lines, "source": "lspci", "vram_bytes": None}
    if sys.platform == "win32":
        raw = command_output(["powershell", "-NoProfile", "-Command", "Get-CimInstance Win32_VideoController | Select-Object -ExpandProperty Name"])
        if raw:
            return {"detected": True, "vendor_hint": None, "details": raw.splitlines(), "source": "Win32_VideoController", "vram_bytes": None}
    return {"detected": None, "vendor_hint": None, "details": None, "source": None, "note": "No supported GPU inventory command found; hardware may still be present."}


def disk_info(path: str) -> dict:
    try:
        usage = shutil.disk_usage(path)
        return {"path": str(Path(path).resolve()), "total_bytes": usage.total, "free_bytes": usage.free}
    except OSError as exc:
        return {"path": path, "error": str(exc)}


def collect(path: str = ".") -> dict:
    return {
        "schema_version": "1.0.0",
        "platform": {"system": platform.system(), "release": platform.release(), "version": platform.version(), "python": platform.python_version()},
        "cpu": cpu_info(),
        "memory": memory_info(),
        "gpu": gpu_info(),
        "storage": disk_info(path),
        "limitations": ["Best-effort inventory only; not a performance benchmark.", "Unknown values are left null.", "GPU memory and accelerator support may require vendor-specific tools."],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--path", default=".", help="filesystem path whose free space should be reported")
    parser.add_argument("--json", metavar="FILE", help="also write JSON report to FILE")
    args = parser.parse_args()
    report = collect(args.path)
    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    print(rendered)
    if args.json:
        target = Path(args.json)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(rendered + "\n", encoding="utf-8")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
