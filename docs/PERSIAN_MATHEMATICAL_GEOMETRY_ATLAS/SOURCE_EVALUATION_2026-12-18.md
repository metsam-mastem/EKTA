# PAMGA Open-Source Candidate Evaluation — 2026-12-18

**Document ID:** EKTA-REV-PAMGA-0001  
**Revision:** 0.1.0  
**Status:** INITIAL METADATA REVIEW — implementation and security audits pending  
**Method:** GitHub repository metadata, default-branch tree, and available README/search descriptions. No source code was copied or executed.

## 1. Evaluation boundary

This is a triage assessment, not a full code, security, maintenance, or legal audit. GitHub license metadata is a discovery signal; the exact LICENSE file and all bundled assets/dependencies still require inspection. Stars and update dates are not quality metrics.

## 2. Candidate comparison

| Candidate | Metadata observed | Strength | Constraint / risk | PAMGA disposition |
|---|---|---|---|---|
| [evoluteur/islamic-patterns](https://github.com/evoluteur/islamic-patterns) | JavaScript; MIT; default branch main; last push 2026-11-12; 10 stars; README describes browser-side SVG/PNG generation and no external libraries | Closest fit for a dependency-free offline browser prototype; documented polygon-contact/Hankin pipeline and multiple tilings | No test directory appeared in the inspected root tree; mathematical edge cases, clipping, weave consistency and export fidelity need independent tests | **Preferred reference candidate** for a future isolated adapter; do not vendor yet |
| [Ehyaei/Kaashi](https://github.com/Ehyaei/Kaashi) | R package; GitHub license metadata absent; last push 2021-12-13; README describes Hankin method and ggplot2 output | Useful R implementation and explanatory examples | License not established from repository metadata; stale last push; dependency and compatibility review pending | **Research only**; no code reuse until license is clarified |
| [TheBeachLab/islamic-geometry](https://github.com/TheBeachLab/islamic-geometry) | GitHub metadata reports MIT; last push 2026-08-18; 57 stars; workshop material references Taprats and Arabeske | Strong learning and computational-design reference; includes examples and design notes | Repository workshop page also states CC-BY-SA for the 2017 workshop material; distinguish repository code license from educational content rights; no test suite identified in the inspected tree | **Curriculum/reference source**; inspect exact file-level rights before reuse |
| [pierrebai/Alhambra](https://github.com/pierrebai/Alhambra) | C++; GPL-2.0; CMake; Qt-related directories; test project present; last push 2024-12-27; 64 stars | Richer desktop mosaic-design and graph/interlacing model; tests exist | GPL-2.0 has distribution/integration implications; native build and Qt stack increase offline packaging cost; latest push older than other candidates | **Architecture and algorithm study**; no integration until license/build review |
| [tavisbarr/GirihTiles](https://github.com/tavisbarr/GirihTiles) | Python; CC0-1.0; FreeCAD scripts; last push 2025-06-03; 0 stars | Narrow, understandable examples for constructing five Girih tile solids | Requires FreeCAD context for intended workflow; no tests detected in inspected tree; limited to tile solids, not full pattern generation | **Fabrication example**; useful for a later CAD adapter |
| [imagirom/pleat](https://github.com/imagirom/pleat) | Python; MIT; CI workflow present; last push 2026-09-10; 6 stars | General tiling library, half-edge/DCEL representation, Euclidean/hyperbolic/spherical geometry and origami tessellation | Not specific to Iranian architecture; API and dependency audit still required | **Computational geometry reference** for advanced topology/tiling work |

## 3. Preliminary selection

1. Keep PAMGA's own mathematical core dependency-free and authoritative for the initial ratio calculator.
2. Use Islamic Patterns as the first candidate for a separately tested browser-based pattern-generation adapter because its described architecture is lightweight and browser-local.
3. Study Alhambra for graph-based interlacing and application architecture, but do not integrate GPL code without an explicit distribution/license decision.
4. Use GirihTiles as a reference for the 3D tile-construction workflow, not as the main pattern engine.
5. Use Pleat for general tiling/topology concepts, not as a substitute for historically grounded Girih algorithms.
6. Keep Kaashi blocked for code reuse until a clear license is confirmed.
7. Keep TheBeachLab's source code and workshop/educational content rights as separate review items.

## 4. Required next audit

- Read each exact LICENSE and NOTICE file, including licenses for bundled assets and examples.
- Inspect package/dependency manifests and transitive dependencies.
- Inspect commit history, open issues, releases, test commands, CI results and known defects.
- Run candidate test suites in isolated environments.
- Reproduce at least two reference patterns from published sources.
- Compare generated geometry against measured or published reference drawings.
- Check numerical degeneracies, boundary clipping, self-intersections, duplicate edges, over/under weave consistency and scale invariance.
- Evaluate export validity for SVG/DXF and later CAD formats.
- Record a separate reuse decision before copying or adapting code.

## 5. Evidence status

Repository metadata: inspected for six candidates.  
Source-code quality: NOT RUN.  
Security/dependency audit: NOT RUN.  
License compatibility decision: NOT RUN.  
Historical pattern fidelity: NOT RUN.  
PAMGA native proportion module: separate implementation; does not depend on these candidates.
