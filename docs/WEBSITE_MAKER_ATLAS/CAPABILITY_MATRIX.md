# Website Maker — Capability Matrix

Legend: **OBSERVED** = directly visible in skill/tool contract; **DOCUMENTED** = stated by skill but not independently verified; **PROPOSED** = EKTA extension; **UNKNOWN** = no observable contract.

| Capability | State | Notes |
|---|---|---|
| Website and landing-page build intake | DOCUMENTED | Main onboarding path |
| Online store, portfolio, blog, booking site | DOCUMENTED | Supported request categories |
| Web app brief | DOCUMENTED | Full-stack builder category may be returned |
| Mobile app brief | DOCUMENTED | Tool category can be expo; exact output constraints require validation |
| Five-question onboarding | OBSERVED | Form shown in initial execution; sequential fallback documented |
| Dynamic question selection | DOCUMENTED | Questions chosen for each project |
| Avoid repeating known information | DOCUMENTED | Explicit workflow rule |
| English prompt generation | OBSERVED | Tool contract and skill require English |
| Prompt length cap | OBSERVED | Tool schema max 3000 characters |
| Project label validation | DOCUMENTED | Skill convention; tool schema max 80 |
| Build link creation | OBSERVED | Tool returned empty URL during initial form-start call |
| Provider handoff | OBSERVED | Returned URL opens external builder |
| Sitemap / starter plan | DOCUMENTED | Produced when user asks for plan |
| SEO title/meta constraints | DOCUMENTED | Starter-plan quality gate: title <=60, meta <=155 |
| Responsive design requirements | DOCUMENTED | Added to relevant website briefs |
| Forms / booking / shop | DOCUMENTED | Include when required by use case |
| Code generation inside plugin | NOT EXPOSED | Route to website-code skill |
| Copy generation inside plugin | NOT EXPOSED | Route to website-copy skill |
| Existing-site review | NOT EXPOSED | Route to website-review skill |
| Source repository export API | UNKNOWN | Not in observed tool schema |
| Hosting / domain / DNS control | UNKNOWN | Not in observed tool schema |
| Payment processing | UNKNOWN | Can be requested in a brief; integration itself not verified |
| Database / authentication runtime | UNKNOWN | Requirements may be described, execution is external |
| Analytics / telemetry | UNKNOWN | No exposed tool |
| Build logs / CI / tests | UNKNOWN | No exposed tool |
| Rollback / versioning | UNKNOWN | No exposed tool |
| Local/offline operation | NOT EXPOSED | Requires independent EKTA implementation |
| Provider-neutral export | PROPOSED | Build via EKTA adapters |
| Automated quality gate | PROPOSED | Add static analysis, accessibility and browser tests |

## Intent routing

| User request | Correct route |
|---|---|
| Make a website/store/portfolio | Website Maker onboarding |
| Write HTML/CSS/React/Next code | website-code |
| Write homepage copy / sitemap / SEO plan | website-copy |
| Audit a live website | website-review |
| Ask what Website Maker can do | Capability explanation; no onboarding questions unless user wants a site |
| Ask for source code or export | Explain no such API is exposed; use independent EKTA build path |

## Brief compilation constraints

- Use only user-provided business facts.
- Do not invent prices, history, clients, testimonials, certifications, locations, opening hours or contact data.
- Include standard pages and requested page sections.
- Convert visual adjectives into concrete direction: palette, typography, texture, layout and interaction.
- Include responsive behavior and SEO where appropriate.
- Add database, accounts, payment or third-party integration only when core use case requires it.
- Do not place secrets, credentials, phone numbers or email addresses in the build brief.
- Keep brief concise, English and within 3000 characters.
