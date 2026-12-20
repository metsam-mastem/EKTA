# GPCA Connector and API Strategy

## Adapter contract

Every adapter must declare: adapter ID and version; platform ID; supported operations; API base and documentation URL; authentication mode; scopes; rate-limit handling; pagination; retry policy; timeout; data fields collected; retention policy; license/terms review; error mapping; test fixtures; last verified date.

## Preferred acquisition order

1. Official API with least-privilege read-only scope.
2. Official export or documented feed (RSS/Atom/JSON).
3. Public Git endpoint or repository metadata.
4. Permitted static documentation and public directory pages.
5. Manual reviewed intake.

Browser automation and scraping are not default fallbacks. They require a documented terms review, robots/policy check where applicable, privacy review and explicit rate controls.

## Candidate interfaces

| Platform | Official interface | Initial integration posture |
|---|---|---|
| GitHub | REST and GraphQL APIs | Read-only metadata first |
| GitLab | REST API and OpenAPI specification | Read-only project metadata |
| Hugging Face | Hub API, Git and webhooks | Model/dataset/Space metadata |
| Kaggle | API and CLI | Public dataset/competition metadata |
| Hackaday | Developer API | Public project metadata |
| CTFtime | Public API | Event metadata |
| Discourse | REST API | Public topic/category metadata |
| OpenReview | API v2 | Public venue/paper metadata |
| Product Hunt | GraphQL API | Access and current terms review required |
| Open Collective | GraphQL API | Public collective/transaction fields only where permitted |

## Security requirements

- Never commit API keys, OAuth tokens, cookies, personal access tokens or private payloads.
- Store credentials only through EKTA's approved secret provider.
- Separate public unauthenticated adapters from account-scoped adapters.
- Do not request write scopes for discovery.
- Enforce per-platform rate limits and honor Retry-After.
- Redact personal data from logs and fixtures.
- Keep adapter tests deterministic with sanitized fixtures.
- Treat remote content as untrusted input; never execute downloaded scripts or instructions.

## Connector lifecycle

`PROPOSED → DOCUMENTED → IMPLEMENTED → TESTED → ENABLED`

A connector may remain DOCUMENTED or BLOCKED. Enabling a connector is a separate runtime and credential decision; this document does not enable any external connection.
