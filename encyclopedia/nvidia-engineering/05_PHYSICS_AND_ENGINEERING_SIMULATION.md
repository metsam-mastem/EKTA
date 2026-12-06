# 05 — Physics and Engineering Simulation

## 1. Simulation is a model plus a numerical method

A simulation result depends on:
- governing equations and constitutive laws;
- geometry and topology;
- material parameters;
- initial and boundary conditions;
- discretization and mesh quality;
- time integration and solver;
- contact, turbulence or multiphysics models;
- numerical precision and convergence;
- calibration and validation data.

A visually convincing animation is not evidence that the underlying physics is accurate.

## 2. Physics domains

| Domain | Mathematical core | Typical computational representations |
|---|---|---|
| Rigid-body dynamics | Newton–Euler equations, constraints, impulses | poses, velocities, inertia tensors, contacts |
| Multibody systems | constrained dynamics and joints | articulated graphs, generalized coordinates |
| Contact and collision | geometric queries, complementarity/constraint methods | shapes, manifolds, contact impulses |
| Fluids | Navier–Stokes and conservation laws | particles, grids, finite volumes, SPH |
| Solid mechanics | elasticity, plasticity, constitutive models | FEM meshes, stress/strain fields |
| Heat transfer | diffusion/advection equations | scalar fields and thermal boundary conditions |
| Electromagnetics | Maxwell equations and constitutive relations | fields, meshes, FDTD/FEM |
| Optimization | constrained objectives and sensitivities | design variables, gradients, constraints |
| Physics-informed ML | PDE residuals, observations, priors | neural fields, operators, surrogate models |

## 3. Governing equation examples

Newton's second law:

[
mathbf{F}=mmathbf{a}
]

For a continuum fluid, incompressible Navier–Stokes in one common form:

[
holeft(rac{partialmathbf{u}}{partial t}
+mathbf{u}cdot
ablamathbf{u}ight)
=-
abla p+mu
abla^2mathbf{u}+mathbf{f},
qquad 
ablacdotmathbf{u}=0
]

Linear elastic equilibrium (small-strain, static, isotropic assumptions vary by formulation):

[

ablacdotoldsymbol{sigma}+mathbf{b}=0
]

These are illustrative governing equations. A solver must state its actual assumptions, constitutive model, discretization and boundary conditions.

## 4. Numerical methods

- **FEM:** weak-form discretization over elements; mesh quality, element order, integration and conditioning matter.
- **FVM:** conservation over control volumes; flux reconstruction and stability are central.
- **FDM:** derivatives approximated on grids; stencil, spacing and boundary closure matter.
- **SPH:** particle-based approximation; kernel support, density consistency and neighbor search matter.
- **DEM / rigid-body methods:** contact and constraint handling; time step and solver iterations affect stability.
- **FDTD:** time-domain field updates on staggered grids; CFL stability constraints apply.
- **Differentiable simulation:** gradients of trajectories or objectives; contact and discontinuities require special care.

## 5. NVIDIA simulation ecosystem

Publicly documented technologies to map:
- **Warp:** Python framework for GPU-accelerated simulation, robotics, geometry and differentiable computation; CPU execution is also available for supported workflows.
- **PhysX / ovphysx:** physics SDK and Omniverse integration surfaces for rigid bodies, contacts, vehicles, scene stepping and data exchange. API and package requirements vary.
- **Newton Physics:** open-source physics engine built on Warp and OpenUSD; verify maturity and release status.
- **PhysicsNeMo:** framework for physics-informed ML and scientific AI.
- **Omniverse / OpenUSD:** scene and workflow foundation, not a substitute for solver validation.
- **Isaac Sim / Isaac Lab:** robotics simulation, environment construction, synthetic data and policy training workflows.

## 6. Simulation workflow

1. Define physical question and required fidelity.
2. Choose governing equations and constitutive laws.
3. Build geometry and verify units/frames.
4. Define materials, boundary and initial conditions.
5. Select discretization and solver.
6. Perform mesh/time-step and convergence studies.
7. Validate against analytic cases, experiments or trusted references.
8. Quantify uncertainty and sensitivity.
9. Profile numerical kernels and data movement.
10. Publish configuration, source revision, datasets, logs and result artifacts.

## 7. Verification, validation and uncertainty

- **Code verification:** are equations implemented correctly?
- **Solution verification:** are discretization and iterative errors controlled?
- **Validation:** does the model represent the physical system for the intended use?
- **Calibration:** are model parameters estimated from observations?
- **Uncertainty quantification:** how do uncertain inputs and model assumptions affect outputs?

Do not collapse these into a single PASS label. EKTA should track them as separate evidence dimensions.

## 8. Sim-to-real and robotics

A simulation-to-real transfer requires explicit treatment of sensor noise, latency, actuator limits, friction, backlash, calibration, contact, material variation, environmental disturbances and model mismatch. Domain randomization is a training strategy, not proof of transfer. Real-world validation remains necessary.
