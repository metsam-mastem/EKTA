# Integration Boundary and Isolation Contract

## Host repository
The Git repository currently used for storage is a hosting container only. PARSEH is isolated in:
- branch: `parseh/standalone-workspace-0.1.0`
- root path: `PARSEH/`

## Prohibited coupling
PARSEH must not:
- import EKTA runtime modules or packages
- reuse EKTA canonical IDs or relation predicates as implicit contracts
- write to paths outside `PARSEH/`
- alter EKTA README, workflows, taxonomy, package manifests or source code
- target the host repository's default branch
- assume a future merge or repository rename

## Allowed future integration
Any future connection must be an explicit, versioned adapter with:
- source and target schema versions
- field mapping and identifier strategy
- conflict and duplicate handling
- provenance retention
- rollback plan
- test fixtures and compatibility matrix
- user approval

## Portability
PARSEH must be exportable as an independent Git repository without rewriting internal paths, identifiers or contracts. Host-specific links are metadata, not domain dependencies.

## Isolation tests
- all changed paths begin with `PARSEH/`
- no default branch movement
- no changes to existing EKTA paths
- no EKTA imports in PARSEH application code
- all registries validate without EKTA schemas
