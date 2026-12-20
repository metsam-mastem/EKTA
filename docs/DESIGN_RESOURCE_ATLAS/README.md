# EKTA Design Resource Vault

**Purpose:** curate dashboard/reporting resources, website and web-app starters, UI kits, Figma resources, AI-native interfaces and toolkits. This catalog is also the asset library foundation for a contextual personal-brand styling system.

## Parallel work layers

1. **Dashboard & reporting:** management dashboards, KPI views, analytics, operational reports, data tables.
2. **Websites & web apps:** landing pages, SaaS shells, responsive layouts, admin starters.
3. **UI systems & component packs:** primitives, design tokens, blocks, icons, typography, themes.
4. **Figma & UX:** UI kits, variables, prototyping, wireframes, handoff and research artifacts.
5. **AI-native UI:** conversation, tool-call, approval, reasoning, agent workspace, prompt composer, trace and streaming states.
6. **Brand/persona styling:** a stable identity core with context-adaptive expression.

## Selection rules

- Maximum 10 admitted downloadable items per functional topic.
- Three curated choices per style group; a style group may contain platform references rather than three mirrored binaries.
- Do not count catalog pages as downloaded assets.
- Exclude broken, obsolete, duplicated, unsafe, inaccessible or license-incompatible resources.
- MIT/Apache/ISC license labels are checked against repository license files when marked verified. Third-party dependencies retain their own licenses.
- Figma Community files are used through Figma unless individual terms permit external copying and redistribution.
- Never run downloaded scripts or package install hooks during intake.

## Downloadable source candidates (license checked)

| Resource | Repo | License | GitHub-reported repository size |
|---|---|---|---:|
| Shadcn Admin | [satnaing/shadcn-admin](https://github.com/satnaing/shadcn-admin) | MIT | ~3.3 MB |
| Shadcn Dashboard + Landing | [shadcnstore/shadcn-dashboard-landing-template](https://github.com/shadcnstore/shadcn-dashboard-landing-template) | MIT | ~9.0 MB |
| Gentelella v4 | [ColorlibHQ/gentelella](https://github.com/ColorlibHQ/gentelella) | MIT | ~72.8 MB |
| shadcn/ui | [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | MIT | ~76.1 MB |

The GitHub repository size is a server-side repository metric, **not** a measured ZIP download size. Actual downloaded bytes must be read from the downloader report.

### Excluded / constrained

- **Square UI:** custom license explicitly disallows redistributing its components/templates as standalone kits or template collections; excluded from mirroring.
- **Vercel AI Elements legacy repo:** deprecated at the end of November 2026; use the current shadcn-native AI Elements docs instead.
- **assistant-ui full monorepo:** MIT, but GitHub reports ~286 MB; keep as package/component reference and avoid downloading the entire monorepo.
- **WunderUI and paid Figma kits:** link-only references until terms permit the intended use.
- **Figma Community:** free and paid resource licenses differ. Do not treat “free” as blanket permission to redistribute source files outside Figma.

## AI interface component strategy

Use the current shadcn/ui AI Elements documentation and install only required components. Consider assistant-ui for a richer chat runtime where its dependencies and integration fit. Do not build a custom chat transcript from scratch if the chosen library already provides streaming, message parts, tool-call rendering, attachments, retries, keyboard access and accessible states.

## Figma policy

Figma is a design environment, not a generic direct-download mirror. Use Community resources in Figma, inspect the exact resource license, record creator and attribution, and export only when the license and product terms allow it. Figma's own documentation describes UI kits as libraries of components/styles/variables and separately explains Community resource licensing.

## Quality gates (same rigor as Office)

Score each candidate 0–5:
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

Admission: at least 38/50, with no score below 3 for accessibility, functional correctness, licensing or security. For runtime starters also require a reproducible build and basic smoke test. For Figma resources, check editable layers, auto-layout, variants, variables, naming, and creator attribution.

## Contextual persona styling — product definition

The desired system is not a theme switcher. It is an **identity-preserving context adaptation engine**.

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

### Required output contract for every adapter

`context.json`, `persona-core.json`, `style-profile.json`, `design-tokens.json`, `components/`, `templates/`, `preview/`, `qa-report.json`, `LICENSES/`, `manifest.json`.

## Download workflow

```bash
python tools/design_resources.py --manifest resources/design/manifest.json --output build/design-vault --dry-run
python tools/design_resources.py --manifest resources/design/manifest.json --output build/design-vault
```

The downloader accepts only entries marked `source-archive` with `license_verified=true` and an explicit archive URL. It validates ZIP structure/CRC, maximum size, license-file presence, SHA-256, then builds a deterministic inventory and ZIP bundle. It does not execute or extract the source.

## Current download state

No binary archive has been downloaded in this session. The source candidates are catalogued and license files were checked for the four MIT repositories above. The download script is prepared for reproducible local or CI execution. Reported repository sizes are estimates only; final downloaded/compressed sizes are reported only after a real transfer.

## Source references

- [Figma UI kits](https://help.figma.com/hc/en-us/articles/24037724065943-Start-designing-with-UI-kits)
- [Figma Community licensing](https://help.figma.com/hc/en-us/articles/360042296374-Figma-Community-copyright-and-licensing)
- [shadcn/ui](https://github.com/shadcn-ui/ui)
- [Shadcn Admin](https://github.com/satnaing/shadcn-admin)
- [Shadcn Dashboard](https://github.com/shadcnstore/shadcn-dashboard-landing-template)
- [Gentelella](https://github.com/ColorlibHQ/gentelella)
- [assistant-ui](https://github.com/assistant-ui/assistant-ui)
- [Current shadcn AI Elements](https://ui.shadcn.com/docs/ai-elements)
