# Reverse Engineering Workflow

1. **Acquire** — fetch public pages or user-authorized screenshots; record timestamp, URL, viewport and response status.
2. **Inventory** — enumerate routes, templates, components, assets, forms, interactions and responsive states.
3. **Measure** — record design tokens, spacing, typography, grid geometry, breakpoints and image ratios.
4. **Model** — map observed pages to reusable templates and data contracts.
5. **Implement** — create clean-room theme and Python reference implementation; isolate platform-specific adapters.
6. **Validate** — compare screenshots at fixed viewports, run route and interaction tests, inspect accessibility and performance.
7. **Package** — version source, assets, manifests, tests, installation instructions and provenance.
8. **Promote** — mark PASS only when evidence and tests exist; otherwise use NOT RUN or BLOCKED.

## Evidence status vocabulary
- PASS: requirement met with attached reproducible evidence.
- FAIL: a check ran and did not meet its acceptance criteria.
- NOT RUN: no check was executed.
- BLOCKED: execution could not proceed due to an external dependency or access limitation.
