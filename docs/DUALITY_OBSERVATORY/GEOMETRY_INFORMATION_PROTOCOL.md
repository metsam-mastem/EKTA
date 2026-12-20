# Geometry and Information Experiment Protocol

**Status:** protocol draft; not an empirical result.

## Purpose

Provide a reproducible way to explore how geometric structure and controlled perturbations affect measurable information properties. This protocol does not infer moral value, truth, intelligence, or meaning from geometry.

## Experimental dimensions

- **Symmetry:** count or proportion of transformations that leave a discrete pattern invariant.
- **Order:** a declared structural regularity measure, such as adjacency agreement or run-length distribution. The exact metric must be named per experiment.
- **Noise:** the fraction of cells or symbols changed by a documented perturbation process.
- **Entropy:** Shannon entropy of the declared symbol distribution, in bits per symbol: H(X) = -Σ p(x) log₂ p(x). For spatial structure, report the symbol entropy and spatial statistic separately; equal symbol entropy does not imply equal structure.

## Minimum experiment record

Every run must record:
1. immutable experiment ID and protocol version;
2. input artifact digest and exact source revision;
3. generator, parameters, random seed and implementation version;
4. declared metrics, units and calculation method;
5. observed outputs, including raw counts where possible;
6. environment and timestamp;
7. limitations, failed runs and deviations.

## Controls and comparisons

- Use a baseline pattern and one-factor-at-a-time perturbations before multi-factor experiments.
- Keep dimensions and symbol alphabet constant when comparing entropy or noise.
- Repeat stochastic runs across declared seeds; report distributions, not only a selected run.
- Separate visual inspection from computed measurements.
- Preserve counterexamples and null results.

## Interpretation labels

- **Descriptive:** reports a measured property.
- **Interpretive:** proposes an explanation; must identify alternatives.
- **Normative:** expresses a value judgment and must identify its human/ethical framework.

No descriptive metric automatically supports an interpretive or normative conclusion.

## Acceptance gate

An experiment is reproducible only when its input, source revision, parameters, seed, metric definitions and environment are available. An experiment is not validated merely because its SVG looks plausible.
