# 03 — Mathematics and Numerical Computing

## 1. Mathematical domains behind accelerated computing

| Domain | Typical objects | NVIDIA software entry points / workload classes |
|---|---|---|
| Linear algebra | vectors, matrices, factorizations, eigenproblems | cuBLAS, cuBLASLt, cuSOLVER |
| Sparse mathematics | sparse matrices, graph Laplacians, sparse linear systems | cuSPARSE, cuGraph and domain libraries |
| Tensor algebra | high-rank tensors, contractions, layouts | cuTENSOR, deep-learning libraries |
| Fourier analysis | DFT/FFT, convolution, spectral methods | cuFFT |
| Probability and statistics | random variables, sampling, Monte Carlo, distributions | cuRAND and application libraries |
| Optimization | gradients, constraints, nonlinear objectives, linear programming | CUDA kernels, cuOpt and domain-specific frameworks |
| Numerical PDEs | finite differences, finite volumes, FEM, spectral methods | Warp, PhysicsNeMo and custom CUDA solvers |
| Computational geometry | intersections, distance fields, meshes, point clouds | OptiX, Warp, graphics/simulation libraries |
| Quantum computing | state vectors, operators, circuits, tensor networks | cuQuantum ecosystem |

Library names are entry points, not proof that a particular algorithm or numerical mode is supported in every release.

## 2. Matrix multiplication

For dense matrices (A in mathbb{R}^{m	imes k}) and (B in mathbb{R}^{k	imes n}):

[
C_{ij}=sum_{p=0}^{k-1} A_{ip}B_{pj}
]

Approximate floating-point work for conventional GEMM is (2mkn) operations. The exact count convention may differ for fused operations and specialized kernels.

Performance depends on tiling, data reuse, memory layout, precision, accumulation, launch overhead and hardware matrix units. For small matrices, launch and dispatch overhead may dominate. For large matrices, memory traffic or compute throughput may dominate.

## 3. Convolution and FFT

A discrete convolution in one dimension:

[
y[n]=sum_k x[k]h[n-k]
]

Convolution may be implemented directly or transformed into pointwise multiplication in the frequency domain, with padding and boundary handling. FFT-based methods can be advantageous for large kernels, but transformation overhead and memory traffic matter.

For a length-(N) DFT:

[
X[k]=sum_{n=0}^{N-1}x[n]e^{-i2pi kn/N}
]

The FFT reduces computational complexity relative to a direct DFT, commonly from (O(N^2)) to (O(Nlog N)) for standard sizes/algorithms.

## 4. Numerical error and conditioning

For a computed result (hat{x}), a basic relative error measure is:

[
e_r=rac{|hat{x}-x_{ref}|}{max(|x_{ref}|,epsilon)}
]

The reference (x_{ref}), norm, epsilon and units must be stated. A small residual does not always imply a small forward error for ill-conditioned problems.

Condition number:

[
kappa(A)=|A||A^{-1}|
]

A high condition number indicates sensitivity to perturbations. Numerical precision, scaling, preconditioning and solver selection should be evaluated against the problem's conditioning.

## 5. Mixed precision

Mixed-precision computing uses different numerical formats for storage, multiplication, accumulation or updates. Evaluate:
- accuracy relative to a high-precision reference;
- convergence and stability;
- dynamic range and overflow;
- quantization error;
- deterministic behavior;
- throughput and memory reduction;
- application-level quality, not just tensor-level error.

Never equate a marketing precision label with a complete numerical contract. Exact formats and accumulation behavior are architecture- and API-specific.

## 6. Iterative numerical methods

Examples include conjugate gradient for suitable symmetric positive-definite systems, GMRES for general systems, multigrid for selected PDE discretizations, iterative refinement, gradient-based optimization and Monte Carlo estimation.

A solver record must include mathematical assumptions, stopping criterion, residual definition, preconditioner, initialization, boundary conditions, discretization, precision, convergence history and failure criteria.

## 7. Automatic differentiation and differentiable simulation

For a function (y=f(x)), automatic differentiation applies chain-rule transformations to a computational graph. Reverse-mode differentiation is efficient for scalar objectives with many inputs; forward mode can be preferable for few input directions.

A differentiable simulator needs gradients through the model, not just a forward trajectory. Contact discontinuities, collisions, branching, numerical stabilization and iterative solvers can make gradients approximate, discontinuous or biased. Record gradient method, approximations and validation against finite differences or analytic cases.

## 8. Required mathematical record

Each computational method should declare:
- problem class and mathematical assumptions;
- inputs, dimensions, units and coordinate conventions;
- algorithm and complexity;
- precision and accumulation;
- error and convergence criteria;
- boundary/initial conditions;
- parallel decomposition and communication;
- reference implementation or analytic test;
- benchmark dataset and provenance;
- known limitations and failure modes.
