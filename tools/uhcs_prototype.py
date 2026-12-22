"""Bounded local UHCS research prototype; no plugin, process, or device execution."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import time
import tracemalloc
import uuid
from pathlib import Path
from statistics import median
from typing import Any


def _canonical(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def _digest(value: Any) -> str:
    return hashlib.sha256(_canonical(value)).hexdigest()


def list_workloads() -> list[dict[str, str]]:
    return [
        {"workload_id": "json_transform", "version": "0.1.0", "description": "Deterministic bounded structured-data transformation"},
        {"workload_id": "matrix_multiply", "version": "0.1.0", "description": "Deterministic bounded CPU matrix multiplication"},
    ]


def validate_workload(workload_id: str, parameters: dict[str, Any] | None = None) -> dict[str, int]:
    params = dict(parameters or {})
    if workload_id == "matrix_multiply":
        if set(params) - {"size"}:
            raise ValueError("Unsupported matrix_multiply parameter")
        size = params.get("size", 12)
        if isinstance(size, bool) or not isinstance(size, int) or not 1 <= size <= 32:
            raise ValueError("size must be an integer from 1 to 32")
        return {"size": size}
    if workload_id == "json_transform":
        if set(params) - {"records"}:
            raise ValueError("Unsupported json_transform parameter")
        records = params.get("records", 100)
        if isinstance(records, bool) or not isinstance(records, int) or not 1 <= records <= 10000:
            raise ValueError("records must be an integer from 1 to 10000")
        return {"records": records}
    raise ValueError(f"Unsupported workload: {workload_id}")


def inventory() -> dict[str, Any]:
    memory_bytes = None
    try:
        page_size = os.sysconf("SC_PAGE_SIZE")
        pages = os.sysconf("SC_PHYS_PAGES")
        if isinstance(page_size, int) and isinstance(pages, int) and page_size > 0 and pages > 0:
            memory_bytes = page_size * pages
    except (AttributeError, OSError, ValueError):
        pass
    return {
        "resource_id": f"host:{platform.system().lower()}:{platform.machine().lower()}",
        "resource_type": "host_cpu",
        "platform": platform.platform(),
        "architecture": platform.machine() or "unknown",
        "logical_cpu_count": os.cpu_count() or 1,
        "python_version": platform.python_version(),
        "physical_memory_bytes": memory_bytes,
        "discovery_method": "Python standard library: platform, os.cpu_count, os.sysconf where available",
        "privileged_access": False,
    }


def _execute_builtin(workload_id: str, params: dict[str, int]) -> dict[str, Any]:
    if workload_id == "json_transform":
        count = params["records"]
        checksum = 0
        for index in range(count):
            value = (index * 17) % 997
            checksum += value if index % 2 == 0 else -value
        return {"records_processed": count, "checksum": checksum}
    size = params["size"]
    left = [[(row * 3 + col * 5) % 11 for col in range(size)] for row in range(size)]
    right = [[(row * 7 + col * 2) % 13 for col in range(size)] for row in range(size)]
    checksum = 0
    for row in range(size):
        for col in range(size):
            checksum += sum(left[row][k] * right[k][col] for k in range(size))
    return {"matrix_size": size, "output_elements": size * size, "checksum": checksum}


def run_workload(
    workload_id: str,
    parameters: dict[str, Any] | None = None,
    *,
    repetitions: int = 3,
    warmups: int = 1,
    execution_profile: str = "cpu",
) -> dict[str, Any]:
    params = validate_workload(workload_id, parameters)
    if execution_profile not in {"cpu", "reference"}:
        raise ValueError("execution_profile must be cpu or reference")
    if isinstance(repetitions, bool) or not isinstance(repetitions, int) or not 1 <= repetitions <= 20:
        raise ValueError("repetitions must be an integer from 1 to 20")
    if isinstance(warmups, bool) or not isinstance(warmups, int) or not 0 <= warmups <= 10:
        raise ValueError("warmups must be an integer from 0 to 10")

    for _ in range(warmups):
        _execute_builtin(workload_id, params)

    measurements = []
    output_digests = []
    for index in range(repetitions):
        tracemalloc.start()
        started = time.perf_counter_ns()
        output = _execute_builtin(workload_id, params)
        duration = time.perf_counter_ns() - started
        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        output_digest = _digest(output)
        output_digests.append(output_digest)
        measurements.append({
            "repetition": index + 1,
            "wall_time_ns": duration,
            "python_allocation_peak_bytes": peak,
            "output_digest": output_digest,
            "status": "PASS",
        })

    reference_only = execution_profile == "reference"
    limitations = (
        ["reference profile is not a simulator", "reference profile is not target-hardware performance"]
        if reference_only else
        ["CPU-only local measurement; no GPU/NPU/FPGA or power/energy measurement",
         "Python allocation peak is not total process or system memory usage"]
    )
    return {
        "run_id": str(uuid.uuid4()),
        "workload_id": workload_id,
        "workload_version": "0.1.0",
        "parameters": params,
        "execution_profile": execution_profile,
        "reference_only": reference_only,
        "status": "PASS" if len(set(output_digests)) == 1 else "FAIL",
        "input_digest": _digest({"workload_id": workload_id, "parameters": params}),
        "output_digest": output_digests[0],
        "configuration_digest": _digest({
            "profile": execution_profile, "repetitions": repetitions,
            "warmups": warmups, "parameters": params,
        }),
        "environment": inventory(),
        "warmups": warmups,
        "repetitions": measurements,
        "limitations": limitations,
        "observed_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }


def _markdown_report(result: dict[str, Any]) -> str:
    times = [item["wall_time_ns"] for item in result["repetitions"]]
    return "\n".join([
        f"# UHCS Run {result['run_id']}", "",
        f"- Workload: `{result['workload_id']}@{result['workload_version']}`",
        f"- Profile: `{result['execution_profile']}`",
        f"- Status: **{result['status']}**",
        f"- Input SHA-256: `{result['input_digest']}`",
        f"- Output SHA-256: `{result['output_digest']}`",
        f"- Median wall time (ns): `{median(times)}`",
        "", "## Limitations", *[f"- {item}" for item in result["limitations"]], "",
        "Raw repetitions and environment are preserved in the adjacent JSON record.", "",
    ])


def save_run(result: dict[str, Any], output_dir: Path, *, overwrite: bool = False) -> dict[str, Path]:
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    stem = f"uhcs-{result['run_id']}"
    json_path = output_dir / f"{stem}.json"
    report_path = output_dir / f"{stem}.md"
    if not overwrite and (json_path.exists() or report_path.exists()):
        raise FileExistsError(f"Run artifact already exists: {stem}")
    created: list[Path] = []
    try:
        mode = "w" if overwrite else "x"
        with json_path.open(mode, encoding="utf-8") as handle:
            json.dump(result, handle, indent=2, sort_keys=True)
            handle.write("\n")
        created.append(json_path)
        with report_path.open(mode, encoding="utf-8") as handle:
            handle.write(_markdown_report(result))
        created.append(report_path)
    except Exception:
        for path in created:
            path.unlink(missing_ok=True)
        raise
    return {"json_path": json_path, "report_path": report_path}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Bounded local UHCS research prototype")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("inventory")
    sub.add_parser("workloads")
    run = sub.add_parser("run")
    run.add_argument("--workload", required=True, choices=[item["workload_id"] for item in list_workloads()])
    run.add_argument("--size", type=int)
    run.add_argument("--records", type=int)
    run.add_argument("--repetitions", type=int, default=3)
    run.add_argument("--warmups", type=int, default=1)
    run.add_argument("--profile", choices=["cpu", "reference"], default="cpu")
    run.add_argument("--output", type=Path, required=True)
    run.add_argument("--overwrite", action="store_true")
    args = parser.parse_args(argv)
    if args.command == "inventory":
        print(json.dumps(inventory(), indent=2, sort_keys=True))
        return 0
    if args.command == "workloads":
        print(json.dumps(list_workloads(), indent=2))
        return 0
    params = {key: value for key, value in (("size", args.size), ("records", args.records)) if value is not None}
    result = run_workload(
        args.workload, params, repetitions=args.repetitions,
        warmups=args.warmups, execution_profile=args.profile,
    )
    paths = save_run(result, args.output, overwrite=args.overwrite)
    print(json.dumps({
        "status": result["status"], "run_id": result["run_id"],
        "json_path": str(paths["json_path"]), "report_path": str(paths["report_path"]),
    }, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
