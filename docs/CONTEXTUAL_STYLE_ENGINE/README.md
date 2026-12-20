# EKTA Contextual Persona Styling Engine

## Product thesis

A personal brand should not wear the same visual and behavioral outfit in every environment. It should adapt to context without losing recognition. EKTA therefore needs an identity kernel plus context-specific style adapters—not a random theme generator.

## Architecture

```text
Persona Identity Kernel
  ├─ Brand DNA / signature / values
  ├─ Voice & vocabulary boundaries
  ├─ Visual invariants / motifs
  └─ Accessibility & safety invariants
          |
Context Interpreter
  ├─ Place / atmosphere / audience / role
  ├─ task / channel / device / culture
  └─ constraints / risk / confidence
          |
Style Policy & Resolver
  ├─ select style family
  ├─ tune density, contrast, type, motion
  ├─ enforce invariants and forbidden drift
  └─ produce rationale + confidence
          |
Adapters
  ├─ Website / Web App / Dashboard
  ├─ Figma / Prototype / UI kit
  ├─ AI agent / Chat / Workflow
  ├─ Office / Report / Presentation
  └─ Avatar / Visual / Voice / Motion
          |
QA + Preview + Approval + Feedback
```

## Context model

Every style decision must be based on an explicit context object:
- `environment`: venue type, atmosphere, physical/digital, lighting, noise, formality.
- `audience`: expertise, relationship, size, expectations, accessibility needs.
- `purpose`: inform, persuade, coordinate, teach, create, operate.
- `channel`: website, mobile app, dashboard, document, presentation, Figma, AI workspace.
- `constraints`: screen size, connectivity, locale, RTL, brand policy, time, data density.
- `risk`: public/private, regulated content, safety critical, privacy level.
- `confidence`: source quality and uncertainty; low confidence requires conservative styling.

## Invariants vs. variables

**Invariants:** persona signature, semantic color meanings, brand mark clearspace, core voice, tone boundaries, accessibility minimums, trust/safety affordances.

**Variables:** surface palette, accent intensity, typography pairing, spacing density, corner radius, imagery, motion intensity, chart style, layout density, copy formality, component composition.

Never adapt identity to the point of impersonation, deception, cultural stereotyping or loss of user recognition.

## Resolver stages

1. Parse context signals and mark unknowns.
2. Map context to constraints; never infer sensitive identity traits.
3. Choose a base style family from the approved style registry.
4. Apply context deltas within bounded token ranges.
5. Generate target-adapter artifacts.
6. Run accessibility, visual consistency, responsive, RTL, security and functional tests.
7. Produce a preview and rationale.
8. Require approval for high-impact identity changes.
9. Store approved style profile and provenance.
10. Learn from explicit feedback; do not silently mutate the identity kernel.

## First style families

- Executive Minimal: low ornament, high clarity, generous whitespace.
- Swiss / Editorial: strong grid, typography and structured narrative.
- Modern Product / SaaS: reusable components, crisp interaction states.
- Data / Command: dense but legible analytics, status and alert semantics.
- Technical / Industrial: diagrams, units, traceability and robust affordances.
- Creative / Portfolio: expressive imagery and controlled motion.
- AI-native / Agentic: conversation, tools, approvals, progress and provenance.
- Adaptive Persona: context-bound variants that preserve identity kernel.

## Token contract

Tokens must be semantic and platform-neutral:
- `color.canvas`, `color.surface`, `color.text.primary`, `color.text.muted`
- `color.brand.core`, `color.brand.contextAccent`
- `color.status.success|warning|danger|info`
- `type.display|heading|body|label|code`
- `space.1..12`, `radius.*`, `elevation.*`
- `density.compact|comfortable|spacious`
- `motion.duration.*`, `motion.easing.*`
- `layout.maxWidth.*`, `layout.grid.*`
- `chart.series.*`, `chart.threshold.*`

Semantic status colors cannot be repurposed as decorative brand accents. All generated themes must preserve WCAG contrast targets and keyboard focus visibility.

## MVP deliverables

1. JSON Schema for Persona Core, Context, Style Profile and Token Set.
2. Deterministic style resolver with bounded overrides.
3. Three adapters: web app, dashboard, AI workspace.
4. Eight style presets.
5. Preview gallery and side-by-side comparison.
6. QA report generator for contrast, responsive breakpoints, RTL and token drift.
7. Human approval and rollback history.

## Static preview gallery (implemented)

A dependency-free HTML gallery now renders all eight registered style presets side by side while keeping the persona's core accent and identity signature visible. It is a review surface, not a production UI adapter.

```bash
python tools/render_style_gallery.py --output build/style-gallery/index.html
```

The design-vault validation workflow compiles this renderer and generates the gallery on relevant changes. The next adapter phase should consume the same semantic tokens to render a real web shell, dashboard and AI workspace, then add browser-level RTL, keyboard and responsive tests.

## Acceptance criteria

- Same persona kernel yields recognizable identity across all eight style families.
- Context changes only permitted variables.
- No contrast failure at text/UI boundaries.
- Keyboard and focus states remain visible.
- Persian RTL and mixed-script layouts pass.
- Theme tokens are deterministic and versioned.
- Adapter output includes source, license and provenance.
- User can preview, approve, reject and revert every generated style.


## Profile-driven web adapter (implemented)

The web adapter consumes the resolved profile JSON and emits a static, dependency-free web shell plus CSS custom properties. It supports LTR/RTL direction, responsive navigation, keyboard focus styling, reduced-motion preferences, and a bounded CSS token allowlist. It deliberately contains placeholder module data and no backend or telemetry.

```bash
python tools/contextual_style_resolver.py --output build/style-profile.json
python tools/build_web_adapter.py --profile build/style-profile.json --output-dir build/web-adapter
```

Outputs: `build/web-adapter/index.html` and `build/web-adapter/theme.css`. CI compiles the adapter, runs its safety/RTL tests, and builds the shell from the sample profile. This is a static adapter MVP; live dashboard data, authentication, agent runtime and production design-system components remain separate integration tasks.
