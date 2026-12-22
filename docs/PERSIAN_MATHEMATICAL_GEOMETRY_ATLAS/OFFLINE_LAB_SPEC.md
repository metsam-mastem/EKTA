# PAMGA Offline Proportion Laboratory
**ID:** EKTA-SPEC-PAMGA-0001 · **Revision:** 0.1.0 · **Status:** IMPLEMENTED — initial CLI slice

## Operations
- `root_ratio(index)`: √n for positive integer n.
- `metallic_ratio(order)`: positive root of x²−nx−1=0.
- `ratio_from_dimensions(width,height)`: long-side / short-side.
- `compare_ratio(...)`: absolute difference and signed target-relative error.
- `fit_rectangle(...)`: preserve area, width or height.
- `ratio_catalog(...)`: deterministic root and metallic family catalog.

## Input contracts
Dimensions and target ratio must be finite and positive. Root index and metallic order must be positive integers; booleans are rejected. Dimensions use one common unit. Ratios are dimensionless. Invalid fit modes raise ValueError. Initial precision is IEEE-754 double.

## CLI
```bash
python tools/pamga/proportion_lab.py catalog --max-root 12 --max-metallic-order 5
python tools/pamga/proportion_lab.py compare 600 400 1.4142135623730951
python tools/pamga/proportion_lab.py fit 600 400 1.4142135623730951 --mode preserve_area
```
JSON is written to stdout; no network calls occur.

## Acceptance
Known values for √2, √5, golden/silver/bronze means; invalid-input rejection; signed error; correct area/width/height preservation; deterministic catalog; unittest coverage.

## Not implemented
Symbolic algebra; SVG/DXF; browser UI; Girih/Hankin generator; image measurement; structural analysis; material optimization; CAM; offline course packaging. Each requires separate specification and tests.
