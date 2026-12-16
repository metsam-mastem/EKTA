# Dependency Audit

## Snapshot
- Source: `source-baseline/lovable/package.json` and `source-baseline/lovable/bun.lock`
- Runtime: React + TypeScript + TanStack Start/Router + Vite + Bun
- UI: Tailwind and shadcn-style primitives
- Graph: D3 selection and zoom
- Tests: Vitest and Testing Library
- Dependency installation: NOT RUN
- Vulnerability scan: NOT RUN
- License scan: NOT RUN
- Bundle analysis: NOT RUN

## Audit procedure
1. Parse direct dependencies and development dependencies.
2. Resolve the lockfile and identify transitive packages.
3. Run a current vulnerability audit with an appropriate package audit tool.
4. Review abandoned, duplicate and oversized packages.
5. Verify package licenses and attribution obligations.
6. Measure bundle contribution and remove unused UI primitives.
7. Pin supported runtime/toolchain versions and document upgrade policy.

## Policy
Do not add a package until an existing capability has been checked. Prefer small, maintained libraries with clear licenses. Keep the lockfile reproducible and update it only with tested dependency changes.
