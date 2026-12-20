# EKTA Design Resource Vault

**Status:** 24 curated resources across 8 visual styles. Each style has exactly 3 resources. No functional topic exceeds 10 resources.

## Parallel work layers

1. **Dashboard & reporting:** management dashboards, KPI views, analytics, operational reports, data tables.
2. **Websites & web apps:** landing pages, SaaS shells, responsive layouts, admin starters.
3. **UI systems & component packs:** primitives, design tokens, blocks, icons, typography, themes.
4. **Figma & UX:** UI kits, variables, prototyping, wireframes, handoff and research artifacts.
5. **AI-native UI:** conversation, tool-call, approval, reasoning, agent workspace, prompt composer, trace and streaming states.
6. **Brand/persona styling:** a stable identity core with context-adaptive expression.

## Style portfolio — 3 choices per style

| Style | Three curated choices |
|---|---|
| Executive Minimal | Shadcn Admin; MUI for Figma Community; Heroicons |
| Swiss / Editorial | shadcn/ui; Open Design Systems directory; IBM Carbon |
| Modern Product / SaaS | Shadcn Dashboard + Landing; Material 3 Figma kit; shadcn component registry |
| Data / Command Center | Gentelella; AdminLTE; Tremor |
| Technical / Industrial | Lucide; Radix Primitives; OpenUI Design System |
| Creative / Portfolio | Tabler Icons; Figma Community; Penpot |
| AI-native / Agentic | Current shadcn AI Elements; assistant-ui; WunderUI (reference only) |
| Adaptive Persona / Brand | Goop Figma kits; Goop React/Tailwind system; Figma variables/modes |

## Functional topic caps

| Topic | Curated count | Maximum |
|---|---:|---:|
| Dashboards & reporting | 4 | 10 |
| Websites & web apps | 1 | 10 |
| UI kits & design systems | 6 | 10 |
| Figma & prototyping | 3 | 10 |
| AI & agent interfaces | 3 | 10 |
| UX research | 2 | 10 |
| Icons & visual assets | 3 | 10 |
| Brand & persona | 2 | 10 |

The list is intentionally curated rather than exhaustive. We can add more items later only if they fill a genuine capability gap and pass the same gates.

## License-checked source archives eligible for automated download

| Resource | Repository | License | GitHub repo-size indicator |
|---|---|---|---:|
| Shadcn Admin | [satnaing/shadcn-admin](https://github.com/satnaing/shadcn-admin) | MIT | ~3.3 MB |
| Shadcn Dashboard + Landing | [shadcnstore/shadcn-dashboard-landing-template](https://github.com/shadcnstore/shadcn-dashboard-landing-template) | MIT | ~9.0 MB |
| Gentelella v4 | [ColorlibHQ/gentelella](https://github.com/ColorlibHQ/gentelella) | MIT | ~72.8 MB |
| shadcn/ui | [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | MIT | ~76.1 MB |
| Tremor | [tremorlabs/tremor](https://github.com/tremorlabs/tremor) | Apache-2.0 | ~4.7 MB |
| Radix Primitives | [radix-ui/primitives](https://github.com/radix-ui/primitives) | MIT | ~24.3 MB |

The size figures above are GitHub repository-size indicators, not measured ZIP transfer sizes. The six values sum to roughly 190 MB of repository-size metadata; actual archive sizes are only known after downloading.

## Constrained or excluded resources

- **AdminLTE:** MIT, but GitHub repository-size indicator is about 150 MB; link/package reference only for this compact pack.
- **IBM Carbon:** Apache-2.0, but its full monorepo is multi-gigabyte; use scoped packages rather than mirroring the full repo.
- **assistant-ui:** MIT, but full monorepo is about 286 MB; use package/component installation.
- **Square UI:** custom license prohibits redistribution or republishing its components/templates as standalone kits or collections; excluded.
- **Vercel AI Elements legacy repo:** deprecated at the end of November 2026; use current shadcn-native AI Elements.
- **WunderUI and paid Figma kits:** link-only references until the exact terms permit the intended use.
- **Figma Community:** file licenses vary. “Free” does not automatically mean unrestricted external mirroring; preserve creator attribution and use the exact resource license.

## Quality gates (score each 0–5)

1. Visual quality and restraint.
2. Responsive behavior (mobile/tablet/desktop).
3. Accessibility: keyboard, focus, semantic structure, contrast.
4. Component completeness and state coverage.
5. Code quality, maintainability and dependency health.
6. Editability and token/theme architecture.
7. RTL/Persian and localization behavior.
8. Offline/local-first compatibility.
9. License, attribution and provenance.
10. Security and file hygiene.

Admission: at least 38/50, with no score below 3 for accessibility, functional correctness, licensing or security. A source archive being eligible for download is **not** the same as passing full functional QA; each project still needs install/build/runtime tests in an isolated environment.

## Contextual persona styling

The intended system is an **identity-preserving context adaptation engine**, not a random theme switcher.

- **Identity kernel (immutable):** persona DNA, signature, core values, recognizable motifs, voice boundaries and non-negotiable accessibility rules.
- **Context envelope (variable):** venue/space, audience, role, culture, formality, task, device, platform, lighting/environment and time.
- **Style policy:** allowed transformations, forbidden drift, contrast and readability thresholds, brand consistency, and confidence.
- **Style adapters:** web, dashboard, mobile, Figma, office documents, presentation, AI assistant, avatar/visual identity, copy and motion.
- **Output bundle:** design tokens, theme variables, typography scale, spacing/grid, components, interaction states, copy/voice profile, assets, preview, rationale and provenance.
- **Feedback loop:** observe context → infer constraints → choose style family → generate theme variants → run QA → apply → collect feedback → update only approved preferences.

### Context adaptation examples

| Context | Expression | Must remain invariant |
|---|---|---|
| Executive meeting | quiet, high-contrast, precise, restrained | identity signature and clarity |
| Engineering workshop | technical, dense-but-readable, diagram-first | same design grammar |
| Creative event | expressive, image-led, more motion | recognizable core palette/voice |
| Public-facing website | accessible, welcoming, responsive | brand mark, tone boundaries |
| AI workspace | information-dense, state-rich, calm | clear hierarchy and trust cues |

## AI interface strategy

Use the current shadcn-native AI Elements docs and install only required components. Consider assistant-ui for richer chat runtime where its dependencies and integration fit. The old Vercel AI Elements repository is deprecated; it is not in the download list.

## Figma policy

Figma is a design environment, not a generic direct-download mirror. Use Community resources in Figma, inspect the exact resource license, record creator and attribution, and export only when the license and product terms allow it. Figma describes UI kits as libraries of components/styles/variables and separately explains Community resource licensing.

## Executable contextual style resolver

The first deterministic resolver MVP is available:
- `resources/design/style-presets.json`: eight style families.
- `resources/design/examples/`: sample identity kernel and context.
- `schemas/persona-core.schema.json` and `schemas/style-context.schema.json`: input contracts.
- `tools/contextual_style_resolver.py`: generates a style profile, preserves the persona signature/core accent, sets RTL for Persian locales, and checks text/canvas contrast.
- `tests/test_contextual_style_resolver.py`: tests identity invariants, bounded overrides, RTL and contrast.

Run:
```bash
python tools/contextual_style_resolver.py
python -m unittest discover -s tests -p "test_contextual_style*.py"
```

This MVP produces tokens and an adapter profile; it does not yet render a full website, Figma file, avatar or motion scene. Those are subsequent adapters.

## Download and CI

Local preview and download:

```bash
python tools/validate_design_manifest.py
python tools/design_resources.py --manifest resources/design/manifest.json --output build/design-vault --dry-run
python tools/design_resources.py --manifest resources/design/manifest.json --output build/design-vault
```

- `design-vault-validate.yml` validates the manifest, downloader syntax and dry-run on changes.
- `design-vault-download.yml` provides a manual design-only download workflow.
- `resource-launch.yml` runs the Office and Design download layers concurrently when their manifests/tools change, and also supports manual dispatch.
- Downloads are never triggered by unrelated pushes. No downloaded code is executed; ZIPs are validated, hashed and packaged without extraction.

## Current download state

**Design acquisition: 6/6 archives downloaded; 0 failures.** The successful parallel launch measured 49,244,032 bytes (46.96 MiB) of source ZIP payload. The six archives passed ZIP validation and SHA-256 verification; license files were detected in all six. The combined inner bundle is 95,185,335 bytes (90.76 MiB), and the GitHub Actions artifact is 95,216,616 bytes (90.79 MiB), including reports and the bundled archive. The artifact is available at [resource launch run #2](https://github.com/metsam-mastem/ekta/actions/runs/50685076443) and is retained until 2027-01-03 21:56 UTC.

**Office acquisition: 0 binary bytes.** Its 30 catalog entries were processed as link-only because the manifest does not yet contain validated direct archive URLs. This layer completed without errors, but it must not be described as a completed Office download. Full measured results and all six SHA-256 hashes are recorded in [the launch report](../RESOURCE_VAULT/LAUNCH_REPORT_2026-12-20.md).

## References

- [Figma UI kits](https://help.figma.com/hc/en-us/articles/24037724065943-Start-designing-with-UI-kits)
- [Figma Community licensing](https://help.figma.com/hc/en-us/articles/360042296374-Figma-Community-copyright-and-licensing)
- [shadcn/ui](https://github.com/shadcn-ui/ui)
- [Shadcn Admin](https://github.com/satnaing/shadcn-admin)
- [Shadcn Dashboard](https://github.com/shadcnstore/shadcn-dashboard-landing-template)
- [Gentelella](https://github.com/ColorlibHQ/gentelella)
- [Tremor](https://github.com/tremorlabs/tremor)
- [Radix Primitives](https://github.com/radix-ui/primitives)
- [Current shadcn AI Elements](https://ui.shadcn.com/docs/ai-elements)
