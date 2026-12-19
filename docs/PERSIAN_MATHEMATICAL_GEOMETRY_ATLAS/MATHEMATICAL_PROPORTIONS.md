# Mathematical Proportions Reference
**ID:** EKTA-KNO-PAMGA-0001 · **Revision:** 0.1.0 · **Status:** PROPOSED

## Ratio convention
For rectangle dimensions w,h > 0:
`r = max(w,h) / min(w,h) >= 1`.
The ratio is dimensionless. Record orientation separately. Convert units before comparison.

## Root rectangles
`r_n = sqrt(n)`, for positive integer n.

| Family member | Exact ratio | Approximation | Geometric note |
|---|---:|---:|---|
| Square | 1 | 1.000000 | Root-1 |
| Root-2 | √2 | 1.414214 | Diagonal of unit square |
| Root-3 | √3 | 1.732051 | Related to equilateral-triangle altitude |
| Root-4 | 2 | 2.000000 | Reducible to 2:1 |
| Root-5 | √5 | 2.236068 | Related to pentagonal diagonal constructions |

This algebraic family does not establish historical use in a building.

## Metallic means
For integer order n ≥ 1, the positive root of `x² - n x - 1 = 0` is:
`μ_n = (n + sqrt(n² + 4)) / 2`.

| Name | Expression | Approximation |
|---|---:|---:|
| Golden mean (n=1) | (1+√5)/2 | 1.618034 |
| Silver mean (n=2) | 1+√2 | 2.414214 |
| Bronze mean (n=3) | (3+√13)/2 | 3.302776 |

Terminology varies; store the defining equation and order, not only the popular name.

## Fibonacci ratios
`F0=0, F1=1, F(n+1)=F(n)+F(n-1)`. Consecutive positive ratios approach φ in the limit. Finite ratios are rational approximants, not φ itself.

## Mean families
Arithmetic: `A=(a+b)/2`; geometric: `G=sqrt(ab)`; harmonic: `H=2ab/(a+b)`, for positive a,b.

## Other families
Rational p:q; trigonometric; regular-polygon chord/side/apothem relations; modular; empirically measured with uncertainty; and optimization-derived under material, cost, structural or fabrication constraints.

## Comparison error
For actual ratio r_a and target r_t > 0:
`absolute_error = |r_a-r_t|`; `relative_error_percent = 100(r_a-r_t)/r_t`.
Relative error is signed and target-relative.

## Area-preserving fit
Given A=wh and target r=w'/h':
`w'=sqrt(A r)`, `h'=sqrt(A/r)`.
This preserves area, not either original side. Alternative modes must state whether width or height is preserved.

## Construction record
Record instruments, starting geometry, constraints, construction steps, proof, exactness assumptions and numerical tolerance.

## Misconceptions
- Golden ratio is not a universal law of beauty.
- A measured match may be coincidence, survey error, later alteration or modular consequence.
- Root, metallic, Fibonacci and empirical ratios are distinct families.
- A4 uses √2 by format design; this does not prove √2 governed a historical monument.
- Do not infer designer intent from modern measurement without documentary or construction evidence.
