# QA and Defect Ledger

## Evidence state
This repository commit contains documentation and a UI scaffold. It does not claim that authentication, authorization, PWA installation, Android packaging or GitHub write operations have passed tests.

## Required test matrix
| Area | Acceptance test | State |
|---|---|---|
| RTL/LTR | Persian and English layout, punctuation, nav and mixed text | NOT RUN |
| Responsive | 360px, 390px, tablet, desktop; no overflow | NOT RUN |
| Keyboard | All actions reachable; focus visible; logical order | NOT RUN |
| Reduced motion | OS preference disables non-essential movement | NOT RUN |
| Offline | Public app shell opens after successful online install | NOT RUN |
| Cache privacy | Private API/data never enters Cache Storage | NOT RUN |
| OIDC | Reject invalid signature, issuer, audience, nonce and expired token | BLOCKED |
| Authorization | Deny unlisted user and unauthorized resource/action | BLOCKED |
| CSRF/XSS | State-changing requests protected; untrusted content encoded | BLOCKED |
| GitHub | Only installed EKTA repo and granted operations are accessible | BLOCKED |
| Agent | Destructive/publishing action requires approval | BLOCKED |
| Android | Signed build, install, upgrade, secure storage and offline test | BLOCKED |

## Current branch review — 2026-12-19\n- [x] Correct malformed literal newline sequences in ELPE UI event handler; remove duplicate job-start branch.\n- [x] Remove artificial demo delays from the deterministic pipeline so displayed progress corresponds to actual stages.\n- [x] Validate workflow step shape and distinguish cancellation from failure.\n- [x] Add regression coverage for unknown-task human review and workflow cancellation.\n- [x] Add conservative low-resource device baseline and require it in the source checker.
- [x] Add a pure device-tier/resource-budget policy with explicit opt-in gating for local models.
- [x] Add native IndexedDB job/event/artifact journal and mark stale running jobs interrupted after a 24-hour no-progress threshold.
- [x] Avoid persisting raw task input/output in the workflow journal by default.
- [x] Add JSON Resume 1.11.0 interoperability schema with source provenance and license notice.
- [x] Add an open-source implementation atlas with reuse/defer decisions.\n- [ ] Execute the updated Node checker and full browser/device matrix. Latest GitHub Actions lookup for the newest branch commit returned no workflow runs; validation is NOT RUN.\n\n## Known issues from prior V2 package
- Previous V2 is a static portfolio prototype, not an authenticated app.
- Contact and career metadata remain incomplete and intentionally unfilled.
- Project art is conceptual, not proof of actual project deliverables.
- PWA cache behavior needs device/browser testing; do not cache private endpoints.
- The original V1 HTML is retained separately; the V2 redesign does not yet reproduce every V1 cinematic scene.

## Automated checks
A zero-dependency Node smoke checker is provided at `tests/check.mjs`; run `npm run check` from this project directory. It verifies required files, JavaScript syntax, JSON parsing, the owner manifest link and exclusion of `/api/` paths from the owner shell cache, deterministic routing, workflow progress, unknown-task review, cancellation behavior and conservative device/model gating. The updated checker has not yet been executed in this session; it does not replace browser, accessibility, auth or device testing.

## Defect workflow
Report exact device/browser, steps, expected result, actual result, screenshot/console output and whether issue reproduces offline. Fix → regression test → record evidence. Do not mark PASS based only on static inspection.
