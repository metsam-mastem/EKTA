# PAMGA Architecture
**ID:** EKTA-ARC-PAMGA-0001 · **Revision:** 0.1.0 · **Status:** PROPOSED

```mermaid
flowchart TD
 EKTA[EKTA Knowledge Architecture]
 CAEA[Creative Arts & Engineering Atlas]
 CESA[Computational Engineering & Spatial Sciences]
 MUA[Mathematical Universe Architecture]
 PAMGA[Persian Mathematical Geometry & Proportion Atlas]
 LAB[Offline Proportion Laboratory]
 SRC[Source and Evidence Records]
 FAB[Future Pattern / Fabrication Adapters]
 EKTA --> CAEA
 EKTA --> CESA
 EKTA --> MUA
 CAEA --> PAMGA
 CESA --> PAMGA
 MUA --> PAMGA
 PAMGA --> LAB
 PAMGA --> SRC
 PAMGA -. planned .-> FAB
```

## Component contracts
| Component | Inputs | Outputs | Authority |
|---|---|---|---|
| Knowledge domain | Reviewed concepts and case studies | Domain records and cross-links | EKTA schemas/taxonomy |
| Mathematical reference | Definitions, derivations, assumptions | Exact expressions and approximations | Mathematics |
| Historical evidence | Manuscripts, surveys, scholarship | Contextual claims and provenance | Source-specific evidence |
| Offline lab | Dimensions and ratio parameters | Comparisons, fitted dimensions, JSON | Deterministic local functions |
| Source register | Bibliographic/repository metadata | Discovery queue and review state | EKTA provenance |
| Learning system | Competencies and exercises | Curriculum and assessment | CAEA |
| Fabrication adapters | Validated geometry and material constraints | CAD/CAM artifacts | Future adapter validation |

## Data flow
Discover → record source and rights → extract claim/method → distinguish source statement from interpretation → search EKTA for existing concepts → link canonical IDs → derive/test mathematics → validate taxonomy and provenance → publish through EKTA review.

## Offline constraints
- Python standard library only for initial calculations.
- Dimensions finite and positive; same unit within an operation.
- Ratios dimensionless; floating-point values are approximations.
- No network, telemetry, external package or remote API in the core.
- Future GUI/PWA must preserve local availability and inspectable exports.

## Trust boundaries
A geometric fit is not historical proof. A visual match is not a verified construction method. A valid pattern is not automatically manufacturable. Fabrication output is not structural certification. No third-party code is vendored in this slice.

## Planned interfaces
CLI JSON exists in initial scope. Browser UI, local API, SVG/DXF, CAD plugins and pattern generators are future work, not implemented claims.
