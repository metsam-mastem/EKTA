# ekta-geometry

Initial dependency-free Rust geometry primitives aligned with EKTA CESA v0.1.

Conventions match the Python reference: finite f64 components; row-major 4x4 matrices multiplying column vectors; no implicit unit/frame conversion; de Casteljau Bezier evaluation; and ray/plane intersection returning None for parallel/coplanar or behind-origin cases.

This crate is not a CAD kernel or robust exact-predicate geometry library. Tests are included but were not executed by the remote GitHub write workflow.
