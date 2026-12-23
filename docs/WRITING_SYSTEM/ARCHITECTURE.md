# Writing Intelligence Stack — Architecture

## Purpose
Writing System is the policy and quality layer for EKTA documentation. It is not a standalone grammar oracle and must not create parallel terminology, evidence or document registries.

## Logical components

| Component | Responsibility | Current state |
|---|---|---|
| Policy core | Precedence, immutability, evidence and status rules | DOCUMENTED |
| Style profiles | Persian, English and bilingual conventions | DOCUMENTED |
| Terminology bridge | Canonical term lookup and alias policy | INITIAL GLOSSARY; repository-wide mapping NOT RUN |
| Bidi guidance | RTL/LTR authoring and rendering requirements | DOCUMENTED; visual validation NOT RUN |
| Static lint | Deterministic suspicious-pattern detection | INITIAL PYTHON TOOL |
| Spell/grammar adapters | Optional language-specific engines | PROPOSED |
| Link/reference validator | Relative Markdown file links and heading fragments | INITIAL PYTHON TOOL; bounded scope |
| Terminology checker | Explicit aliases from provisional JSON registry | INITIAL PYTHON TOOL; no semantic inference |
| Document lifecycle validator | Scoped document index, status, owner, review date and validation evidence | INITIAL PYTHON TOOL; reuses canonical artifact policy |
| Render test harness | Renderer-specific screenshots/fixtures | PROPOSED |
| Review workflow | Human editorial and domain review | DOCUMENTED |

## Onion layers

1. Governance: authority, safety, privacy, evidence integrity and conflict resolution.
2. Intent: audience, language, purpose, scope and acceptance criteria.
3. Information architecture: outline, hierarchy, navigation and continuity.
4. Content integrity: claims, sources, provenance, uncertainty and completeness.
5. Language intelligence: orthography, grammar, terminology, translation and tone.
6. Bidi and typography: Unicode, direction, punctuation, spacing and font behavior.
7. Format adapters: Markdown, HTML, PDF, UI, code and machine-readable data.
8. QA: lint, tests, rendering, editorial review and domain review.
9. Lifecycle: versioning, ownership, change history, deprecation and maintenance.

Outer layers are execution-facing; inner layers govern invariants. A lower layer cannot silently override a higher one.

## Data contract for a future finding

A finding should carry: rule_id, severity, file, line/column, language/context, excerpt (redacted if needed), explanation, suggested action, confidence, tool/version, and whether the finding is deterministic or advisory. The system must never apply a semantic rewrite automatically.

## Adapter boundary

Language engines are adapters, not authorities. They must be optional, replaceable, versioned and usable offline where licensing and package availability permit. The core must work without network access and without downloading large models. Every adapter declares supported language, dialect, script, license, resource footprint, offline status and known limitations.

## Safety and preservation invariants
- Never mutate source during lint.
- Exclude code, URLs, identifiers, quoted source and machine-readable blocks from generic language transformations.
- Never infer correctness from a language detector alone.
- Keep original and edited versions traceable where content is transformed.
- Do not upload private documents to third-party services by default.
- Do not claim grammar correctness from regex or spelling checks.

## Integration boundaries
Use EKTA's existing governance, taxonomy, source/evidence and knowledge registries. The scoped document registry indexes Writing System documents only; lifecycle vocabulary and policy remain governed by `docs/CANONICAL_ARTIFACT_POLICY.md`. Do not clone the repository-wide asset registry or create a competing governance authority. Before connecting to any existing registry, inspect its schema and owner. This package is a writing policy and tooling layer, not a second canonical knowledge graph.
