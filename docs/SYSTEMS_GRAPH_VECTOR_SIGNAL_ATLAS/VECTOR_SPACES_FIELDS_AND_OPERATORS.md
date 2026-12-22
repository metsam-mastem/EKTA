# Vector Spaces, Fields and Operators

## 1. Vector concept family

A vector is an element of a vector space over a field. Its meaning is determined by the space and its operations, not by a drawing convention. Distinguish:
- free vector, position vector and displacement vector;
- coordinate tuple and geometric vector;
- covector/dual vector;
- basis vector and component;
- tangent/cotangent vector;
- state, feature and embedding vectors (application-specific semantics).

## 2. Linear algebra structures

- Scalar field; vector space; subspace; span; linear independence; basis; dimension.
- Linear combination; linear map; kernel; image; rank-nullity.
- Matrix, transpose, inverse, determinant, trace and matrix factorization.
- Inner-product space, normed space, metric space and orthogonality.
- Eigenvalues/eigenvectors, diagonalization, spectral decomposition.
- Singular value decomposition (SVD), QR, LU and Cholesky factorization.
- Tensor products, multilinear maps and tensor spaces.
- Affine spaces and affine transformations (not vector spaces without a chosen origin).

## 3. Vector calculus and fields

- Scalar field: assigns a scalar to each point.
- Vector field: assigns a vector to each point.
- Gradient: local direction/rate of scalar-field increase.
- Divergence: local source/sink density of a vector field.
- Curl: local rotational tendency in three dimensions.
- Line, surface and volume integrals.
- Flux, circulation, conservative fields and potential functions.
- Jacobian and Hessian for local linear/quadratic behavior.
- Differential forms and generalized Stokes theorem for coordinate-independent formulations.

## 4. Coordinate systems and transformations

Cartesian, polar, cylindrical, spherical, curvilinear and homogeneous coordinates. A coordinate tuple is meaningful only with declared frame, axis ordering, units, origin, handedness and transformation. Distinguish passive coordinate change from active transformation of an object.

For a basis change, coordinate components transform inversely to basis vectors so the represented geometric vector remains invariant. Do not treat screen pixels as physical coordinates without a declared mapping.

## 5. Vector-valued data and computational uses

- State vectors in control and estimation.
- Feature vectors and embeddings in machine learning.
- Displacement/velocity/acceleration vectors in mechanics.
- Electric and magnetic fields in electromagnetics.
- Flow velocity and force fields in fluid mechanics.
- Gradient vectors in optimization.
- Normal/tangent vectors in geometry and graphics.
- Basis vectors in finite-element and numerical methods.

## 6. Numerical concerns

Floating-point roundoff, conditioning, numerical stability, scaling, sparsity, cancellation, overflow/underflow and tolerance selection. A small residual is evidence about a computed solution, not by itself a proof of model correctness. Distinguish exact symbolic results from approximate numerical outputs.

## 7. Connections to graphs and signals

- Graph embeddings map nodes to vector spaces; embedding similarity does not automatically imply a canonical relation.
- Graph signals assign values/features to vertices or edges.
- Vector fields on meshes/graphs require explicit tangent/edge/vertex semantics.
- Multivariate signals are vector-valued time series.
- State-space models use vectors for latent state and observations.

## 8. MUA integration

Use MUA's Universal Mathematical Object and coordinate-frame contracts. Do not create a second mathematical schema. Candidate UMO kinds include VECTOR, VECTOR_SPACE, LINEAR_MAP, MATRIX, SCALAR_FIELD, VECTOR_FIELD, TENSOR, and COORDINATE_FRAME; these are taxonomy candidates pending MUA governance, not approved identifiers.
