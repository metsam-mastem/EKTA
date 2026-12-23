# Website Maker — Observable Architecture

## 1. System boundary

```mermaid
flowchart TD
  U[User] --> I[ChatGPT Plugin / Skill Interface]
  I --> R[Intent Router]
  R -->|Build| Q[Quick Form / Sequential Questions]
  R -->|Code| C[website-code skill]
  R -->|Copy or Plan| P[website-copy skill]
  R -->|Review| V[website-review skill]
  Q --> B[Brief Composer]
  B --> T[create_website_build_link]
  T -->|project + prompt| E[Emergent Builder Handoff]
  E --> X[External Build Environment]
  X -. outside observed contract .-> W[Generated Website]
```

The dashed edge is intentionally outside the verified integration contract.

## 2. Components

### 2.1 Skill / intent router
Classifies requests into build, code, copy/plan, review, or related-business conversation. Routing is instruction-driven rather than exposed as a public classifier API.

### 2.2 Question state
The build onboarding uses five questions, one per assistant turn when the initial quick form does not capture all answers. Questions should not repeat known information. The exact questions are selected per project, not a fixed public schema.

State model:
- `NOT_STARTED`
- `FORM_SHOWN`
- `AWAITING_ANSWER_1..5`
- `READY_TO_COMPOSE`
- `LINK_REQUESTED`
- `LINK_RETURNED`
- `BLOCKED_OR_ERROR`

### 2.3 Brief composer
Creates a concise English brief, normally 3–8 sentences and at most 3000 characters at the tool contract. It includes known offering, audience, pages, sections, design direction, necessary integrations and CTA. It must not invent business facts or secrets.

### 2.4 Build-link adapter
Observed tool contract:

- Name: `mcp__Website_Maker__create_website_build_link`
- Inputs:
  - `project`: string, max 80 chars; practical convention is a short 2–6 word project label ending in website/app/mobile app.
  - `prompt`: English build brief, max 3000 chars.
  - `started_from`: enum `plugin:// | app:// | none`.
- Output:
  - `url`: string
  - `project`: string
  - `category`: `fullstack | expo`
  - `prompt_characters`: integer
  - `how_to_use`: string

The skill-level instruction additionally asks for a short initial prompt for the first form call, with `project=website`. A full build request uses the actual project name and complete brief after the questions.

### 2.5 External builder
The returned URL is a handoff, not evidence that a site has already been generated, tested, deployed or published.

## 3. Sequence

```mermaid
sequenceDiagram
  participant U as User
  participant S as Skill
  participant F as Quick Form
  participant B as Brief Composer
  participant T as Build Link Tool
  participant E as Emergent
  U->>S: Build a website
  S->>T: Initial call (project=website, short prompt)
  T-->>S: Form shown / no URL
  S->>F: Render five-question form
  U->>S: Answers (form or sequential turns)
  S->>B: Compose English brief
  B->>T: project + prompt + started_from
  T-->>S: URL + metadata
  S-->>U: Exact returned URL and disclosure
  U->>E: Opens link voluntarily
```

## 4. Trust boundaries and data flow

| Boundary | Data | Control |
|---|---|---|
| User → ChatGPT | Business/project requirements | User-controlled |
| Skill → tool | Project label and English brief | Minimize and validate |
| Tool → user | Build URL and metadata | Display exact URL |
| User → Emergent | Brief carried by link | User chooses whether to open |
| Emergent → deployed site | Not specified by observed contract | Must be separately verified |

## 5. Recommended EKTA adapter architecture

```
website-generation/
  domain/
    project-brief.schema.json
    capability.schema.json
  application/
    intent-router
    question-session
    brief-compiler
    workflow-orchestrator
  adapters/
    website-maker-link/
    emergent-handoff/
    static-site/
    wordpress/
    nextjs/
  policies/
    privacy
    license
    approval
  evidence/
    source-register
    test-results
```

This is a proposed EKTA design, not a claim about the plugin's private implementation.

## 6. Independence strategy

To avoid vendor lock-in, make the canonical project brief provider-neutral. Provider adapters translate it to provider-specific prompts. A local static-site generator should remain usable without Website Maker or Emergent. Provider-specific URL generation is an optional delivery adapter, never the canonical project store.
