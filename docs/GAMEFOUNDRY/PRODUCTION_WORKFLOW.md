# GameFoundry Production Workflow
**ID:** EKTA-GAMEFOUNDRY-WORKFLOW-0001

## Lifecycle
1. **Intake:** capture idea, genre, audience, platform, constraints, accessibility requirements and success criteria.
2. **Feasibility:** choose target hardware/runtime, engine family, license posture, team capability, estimated download/storage and distribution route.
3. **Design:** create GDD, core loop, player verbs, progression map, interaction model, narrative, UI flow and risk register.
4. **Project initialization:** create EKTA project envelope, native engine project, pinned engine version, target profiles and asset provenance ledger.
5. **Vertical slice:** complete one playable loop with movement/input, camera, collision, one encounter, feedback, UI and a packaged build.
6. **Production:** expand levels, mechanics, animation, audio, narrative, localization and accessibility.
7. **Build:** resolve pinned dependencies from cache, execute adapter in isolated workspace, capture logs and output hashes.
8. **Verification:** static checks, unit tests, gameplay tests, browser/device smoke, performance profiling, accessibility and license review.
9. **Release:** produce signed/hashed package, source bundle, changelog, manifest, evidence report, known limitations and rollback instructions.
10. **Maintenance:** triage, reproduce, patch, retest and preserve the original artifact lineage.

## Production roles
Creative director; game designer; level designer; gameplay engineer; engine/toolchain engineer; 2D/3D artist; technical artist; animator; UI/UX designer; audio designer; narrative/localization; QA; build/release engineer; security and license reviewer.

Roles may be combined on small projects, but approval gates must remain explicit.

## Core project artifacts
- Game Design Document (GDD) and acceptance criteria.
- Architecture decision records and engine selection record.
- Project manifest and native project files.
- Asset catalog with creator, license, source, hash and transformations.
- Scene/level map, input map and save schema.
- Build profiles and dependency lockfiles.
- Test plan, test results, profiler traces and bug reports.
- Release package, SBOM/dependency inventory, checksums and changelog.

## Milestone gates
| Gate | Exit criteria |
|---|---|
| G0 — Feasibility | target, engine, licensing and device constraints known |
| G1 — Vertical slice | one end-to-end loop playable on target |
| G2 — Alpha | core systems and representative content complete |
| G3 — Beta | content complete; no unresolved release-blocking defects |
| G4 — RC | release candidate passes target QA, security and rights checks |
| G5 — Release | artifacts, provenance, documentation and rollback verified |

## Work modes
- **Offline:** use cached toolchains, local projects, browser preview, local tests and local artifact store.
- **Hybrid:** fetch pinned packages through an approved cache; all project work remains locally reproducible.
- **CI:** build only on declared runners with known OS/architecture and cached dependencies; do not assume GPU or proprietary SDK availability.
- **Mobile:** remote build can be useful for constrained devices, but signing keys remain outside the repository and device validation is still required.

## Decision record template
Record problem, constraints, options, evaluation criteria, decision, rejected alternatives, risks, license, toolchain version, download size, target platforms, test evidence and review date.
