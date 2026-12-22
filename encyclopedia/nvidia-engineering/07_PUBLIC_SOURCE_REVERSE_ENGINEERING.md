# 07 — Public-Source Reverse-Engineering Protocol

**Boundary:** lawful, non-invasive, evidence-led reconstruction from public materials and authorized experiments.

## 1. Objective

Reconstruct the observable architecture, interfaces, mathematical behavior, performance envelope and integration constraints of NVIDIA technologies without claiming access to confidential source code, unpublished die details, trade secrets or restricted documentation.

## 2. Evidence ladder

| Level | Evidence | Permitted conclusion |
|---|---|---|
| E0 | Marketing statement or broad product page | Vendor-stated positioning only |
| E1 | Official API/SDK documentation and release notes | Documented interface/behavior within stated version |
| E2 | Architecture/tuning guide, white paper, patent or public technical paper | Published design description, with scope limits |
| E3 | Public source code, samples, tests and issue history | Observable implementation of that repository revision |
| E4 | Reproducible black-box experiment on authorized hardware | Measured behavior under recorded conditions |
| E5 | Independent replication and cross-validation | Stronger confidence in the measured claim |
| E6 | Physical inspection or silicon-level measurement by authorized specialists | Only the directly observed physical property; no unsupported extrapolation |

Evidence level is not a quality score by itself. A flawed experiment at E4 is weaker than a precise, relevant specification at E1.

## 3. Investigation procedure

1. Define a narrow question (e.g. kernel launch overhead, matrix precision, scene stepping semantics).
2. Record product, SKU, GPU generation, driver, toolkit, OS, framework and API version.
3. Collect primary documentation, release notes, public repositories, licenses and known limitations.
4. Identify what is specified, what is implementation detail, and what is unknown.
5. Build the smallest safe reproducer using supported APIs and public examples.
6. Establish a CPU/high-precision/reference implementation where feasible.
7. Vary one factor at a time: shape, precision, memory layout, batch size, concurrency or topology.
8. Capture raw outputs, logs, traces, source commit, binary hash and measurement environment.
9. Repeat runs and quantify variance.
10. Seek independent replication or compare with a second method.
11. Publish only bounded claims with explicit uncertainty and provenance.

## 4. Claim record

Every claim should contain:
- claim ID (workstream-local until canonical EKTA ID approval);
- exact statement and scope;
- claim class: documented / source-observed / experimentally measured / inferred / unknown;
- source URL, title, version, revision and access date;
- hardware/software configuration;
- method, inputs, controls and raw evidence;
- confidence rationale and uncertainty;
- conflicting evidence and known limitations;
- license/reuse notes;
- reviewer and review date.

## 5. Safe experiment boundary

Use only hardware and software the investigator is authorized to inspect. Do not bypass access controls, extract protected firmware, defeat security mechanisms, probe restricted interfaces, or violate licenses/terms. Do not open or electrically probe powered hardware without suitable training and safety controls. Physical inspection must not damage devices or expose hazardous voltages.

## 6. Reverse-engineering outputs

- architecture map with fact/inference labels;
- API behavior matrix;
- data-flow and memory-flow diagrams;
- algorithm reconstruction with assumptions;
- compatibility matrix;
- benchmark harness and raw results;
- unresolved questions register;
- confidence and evidence matrix;
- reproducibility instructions.

## 7. Anti-patterns

- inferring exact core count or internal scheduling from benchmark timing;
- treating one sample as a complete API specification;
- treating a repository's default branch as a stable release;
- equating marketing peak performance with application throughput;
- extrapolating one GPU SKU to an entire family;
- claiming physical validation from simulation;
- reproducing proprietary code or documents without rights;
- converting a plausible inference into a verified fact.
