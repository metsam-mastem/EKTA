#!/usr/bin/env python3
"""Command-line entry point for AIVID ZIP intake."""
from __future__ import annotations

import sys
from pathlib import Path

RUNTIME = Path(__file__).resolve().parents[1] / "runtime"
if str(RUNTIME) not in sys.path:
    sys.path.insert(0, str(RUNTIME))

from ekta_runtime.visual_identity import main

if __name__ == "__main__":
    raise SystemExit(main())
