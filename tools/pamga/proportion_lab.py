"""Dependency-free mathematical utilities for PAMGA; no network access required."""
from __future__ import annotations
import argparse
import json
import math
from typing import Any


def _positive_finite(value: float, name: str) -> float:
    value = float(value)
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be a positive finite number")
    return value


def root_ratio(index: int) -> float:
    """Return sqrt(index), requiring a positive integer index."""
    if isinstance(index, bool) or not isinstance(index, int) or index < 1:
        raise ValueError("index must be a positive integer")
    return math.sqrt(index)


def metallic_ratio(order: int) -> float:
    """Return the order-n metallic mean: (n + sqrt(n² + 4)) / 2."""
    if isinstance(order, bool) or not isinstance(order, int) or order < 1:
        raise ValueError("order must be a positive integer")
    return (order + math.sqrt(order * order + 4.0)) / 2.0


def ratio_from_dimensions(width: float, height: float) -> float:
    """Return long-side / short-side ratio for positive rectangle dimensions."""
    w, h = _positive_finite(width, "width"), _positive_finite(height, "height")
    return max(w, h) / min(w, h)


def compare_ratio(width: float, height: float, target_ratio: float) -> dict[str, float]:
    """Compare aspect ratio with target; relative error is signed and target-based."""
    actual = ratio_from_dimensions(width, height)
    target = _positive_finite(target_ratio, "target_ratio")
    delta = actual - target
    return {"actual_ratio": actual, "target_ratio": target,
            "absolute_difference": abs(delta),
            "relative_error_percent": delta / target * 100.0}


def fit_rectangle(width: float, height: float, target_ratio: float, *,
                  mode: str = "preserve_area") -> dict[str, float | str]:
    """Fit target ratio while preserving area, width, or height."""
    w, h = _positive_finite(width, "width"), _positive_finite(height, "height")
    ratio = _positive_finite(target_ratio, "target_ratio")
    if mode == "preserve_area":
        area = w * h
        new_width, new_height = math.sqrt(area * ratio), math.sqrt(area / ratio)
    elif mode == "preserve_width":
        new_width, new_height = w, w / ratio
    elif mode == "preserve_height":
        new_height, new_width = h, h * ratio
    else:
        raise ValueError("mode must be preserve_area, preserve_width, or preserve_height")
    return {"width": new_width, "height": new_height,
            "area": new_width * new_height, "ratio": ratio, "mode": mode}


def ratio_catalog(max_root: int = 12, max_metallic_order: int = 5) -> list[dict[str, Any]]:
    """Return deterministic root and metallic ratio family entries."""
    for value, name in ((max_root, "max_root"), (max_metallic_order, "max_metallic_order")):
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise ValueError(f"{name} must be a positive integer")
    items = []
    for n in range(1, max_root + 1):
        items.append({"family": "root", "id": f"ROOT-{n:02d}",
                      "name": f"Root-{n} rectangle", "expression": f"sqrt({n})",
                      "ratio": root_ratio(n),
                      "note": "Mathematical family; historical use requires separate evidence."})
    for n in range(1, max_metallic_order + 1):
        items.append({"family": "metallic", "id": f"METALLIC-{n:02d}",
                      "name": f"Order-{n} metallic mean",
                      "expression": f"({n} + sqrt({n*n} + 4)) / 2",
                      "ratio": metallic_ratio(n),
                      "note": "Algebraic family; not proof of historical design use."})
    return items


def _main() -> None:
    parser = argparse.ArgumentParser(description="PAMGA offline proportion laboratory")
    sub = parser.add_subparsers(dest="command", required=True)
    catalog = sub.add_parser("catalog")
    catalog.add_argument("--max-root", type=int, default=12)
    catalog.add_argument("--max-metallic-order", type=int, default=5)
    compare = sub.add_parser("compare")
    compare.add_argument("width", type=float)
    compare.add_argument("height", type=float)
    compare.add_argument("target_ratio", type=float)
    fit = sub.add_parser("fit")
    fit.add_argument("width", type=float)
    fit.add_argument("height", type=float)
    fit.add_argument("target_ratio", type=float)
    fit.add_argument("--mode", choices=("preserve_area", "preserve_width", "preserve_height"), default="preserve_area")
    args = parser.parse_args()
    if args.command == "catalog":
        result: Any = ratio_catalog(args.max_root, args.max_metallic_order)
    elif args.command == "compare":
        result = compare_ratio(args.width, args.height, args.target_ratio)
    else:
        result = fit_rectangle(args.width, args.height, args.target_ratio, mode=args.mode)
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    _main()
