#!/usr/bin/env python3
"""Repository-root launcher for EKTA's offline bundle engine."""
from pathlib import Path
import sys

RUNTIME_ROOT = Path(__file__).resolve().parents[1] / "runtime"
sys.path.insert(0, str(RUNTIME_ROOT))

from ekta_runtime.offline_bundle import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
