"""Synthetic microbenchmark for the decoded-text response runtime.

Run from repository root:
    python benchmarks/qr_fast_response_benchmark.py --iterations 1000

This measures envelope verification, replay-store access and local dispatch.
It does not measure camera capture or barcode decoding.
"""
from __future__ import annotations

import argparse
import json
import math
import statistics
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime"))

from ekta_runtime.qr_response import (
    FastResponseRuntime,
    SQLiteReplayStore,
    create_signed_envelope,
)


def percentile(values: list[float], quantile: float) -> float:
    ordered = sorted(values)
    index = min(len(ordered) - 1, max(0, math.ceil(len(ordered) * quantile) - 1))
    return ordered[index]


def run(iterations: int) -> dict[str, float | int | str]:
    key = b"benchmark-key-material-at-least-32-bytes"
    store = SQLiteReplayStore()
    runtime = FastResponseRuntime(
        keyring={"bench": key},
        handlers={"benchmark.noop": lambda payload: {"ok": True}},
        replay_store=store,
    )
    durations_ms: list[float] = []
    start = time.perf_counter()
    now = int(time.time())
    for index in range(iterations):
        encoded = create_signed_envelope(
            "benchmark.noop", {"sequence": index},
            key_id="bench", key=key, issued_at=now,
            expires_at=now + 120, nonce=f"benchmark-nonce-{index:012d}",
        )
        tick = time.perf_counter_ns()
        result = runtime.process(encoded, now=now + 1)
        durations_ms.append((time.perf_counter_ns() - tick) / 1_000_000)
        if result["status"] != "EXECUTED":
            raise RuntimeError(f"benchmark action failed: {result}")
    elapsed = time.perf_counter() - start
    store.close()
    return {
        "status": "MEASURED",
        "iterations": iterations,
        "elapsed_seconds": round(elapsed, 6),
        "throughput_ops_per_second": round(iterations / elapsed, 2),
        "latency_p50_ms": round(statistics.median(durations_ms), 4),
        "latency_p95_ms": round(percentile(durations_ms, 0.95), 4),
        "latency_max_ms": round(max(durations_ms), 4),
        "measurement_scope": "envelope verify + SQLite replay check + local handler; excludes image decode",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--iterations", type=int, default=1000)
    args = parser.parse_args()
    if args.iterations < 10 or args.iterations > 100_000:
        parser.error("--iterations must be between 10 and 100000")
    print(json.dumps(run(args.iterations), indent=2))
