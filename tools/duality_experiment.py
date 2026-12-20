#!/usr/bin/env python3
"""Deterministic, local-only geometry/information experiment runner."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


def generate_grid(width: int, height: int, seed: int) -> list[list[int]]:
    if width < 2 or height < 1:
        raise ValueError("width must be >= 2 and height must be >= 1")
    rng = random.Random(seed)
    return [[rng.randrange(2) for _ in range(width)] for _ in range(height)]


def perturb(grid: list[list[int]], fraction: float, seed: int) -> list[list[int]]:
    if not 0 <= fraction <= 1:
        raise ValueError("noise fraction must be in [0, 1]")
    result = [row[:] for row in grid]
    cells = [(y, x) for y, row in enumerate(grid) for x in range(len(row))]
    count = round(len(cells) * fraction)
    for y, x in random.Random(seed).sample(cells, count):
        result[y][x] ^= 1
    return result


def symbol_entropy(grid: list[list[int]]) -> float:
    values = [cell for row in grid for cell in row]
    total = len(values)
    return -sum((n / total) * math.log2(n / total) for n in Counter(values).values())


def vertical_symmetry_ratio(grid: list[list[int]]) -> float:
    pairs = [(row[x], row[-1 - x]) for row in grid for x in range(len(row) // 2)]
    if not pairs:
        return 1.0
    return sum(a == b for a, b in pairs) / len(pairs)


def changed_fraction(before: list[list[int]], after: list[list[int]]) -> float:
    pairs = [(a, b) for r1, r2 in zip(before, after) for a, b in zip(r1, r2)]
    return sum(a != b for a, b in pairs) / len(pairs)


def run(width: int, height: int, seed: int, noise: float, revision: str) -> dict:
    if len(revision) != 40 or any(c not in "0123456789abcdef" for c in revision):
        raise ValueError("revision must be a 40-character lowercase git SHA")
    base = generate_grid(width, height, seed)
    observed = perturb(base, noise, seed + 1)
    raw = json.dumps(base, separators=(",", ":")).encode()
    return {
        "protocol_version": "0.1.0",
        "status": "RUN",
        "source_revision": revision,
        "input_artifact": {
            "uri": "generated://deterministic-grid-pattern",
            "sha256": hashlib.sha256(raw).hexdigest()
        },
        "generator": {"name": "deterministic-grid-pattern", "version": "0.1.0"},
        "parameters": {"width": width, "height": height, "seed": seed,
                       "noise_fraction_requested": noise, "perturbation_seed": seed + 1},
        "metrics": [
            {"name": "symbol_entropy", "unit": "bits_per_symbol", "method": "shannon-discrete"},
            {"name": "symmetry_ratio", "unit": "fraction", "method": "vertical-reflection-cell-pair-agreement"},
            {"name": "noise_fraction_observed", "unit": "fraction", "method": "changed-cells-over-total-cells"}
        ],
        "observations": [
            {"name": "symbol_entropy", "value": symbol_entropy(observed)},
            {"name": "symmetry_ratio", "value": vertical_symmetry_ratio(observed)},
            {"name": "noise_fraction_observed", "value": changed_fraction(base, observed)}
        ],
        "interpretation": {"label": "descriptive", "claim": "Computed properties of a generated binary grid only.",
                           "alternatives": []},
        "environment": "Python standard library; record Python version and platform when archiving.",
        "observed_at": datetime.now(timezone.utc).isoformat(),
        "limitations": [
            "Binary symbol entropy ignores spatial arrangement; symmetry is vertical-reflection pair agreement.",
            "These metrics do not measure meaning, truth, intelligence or moral value."
        ]
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=32)
    parser.add_argument("--height", type=int, default=32)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--noise", type=float, default=0.0)
    parser.add_argument("--revision", required=True, help="40-character git commit SHA")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = run(args.width, args.height, args.seed, args.noise, args.revision)
    payload = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(payload, encoding="utf-8")
    else:
        print(payload)


if __name__ == "__main__":
    main()
