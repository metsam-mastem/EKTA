# Research Sources and Decision Traceability

Accessed 2026-12-19.

1. W3C, WCAG 2.2 — accessibility baseline: https://www.w3.org/TR/WCAG22/
2. MDN, Service Worker API: https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers
3. MDN, PWA caching: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Caching
4. MDN, prefers-reduced-motion: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion
5. Google Identity, backend authentication: https://developers.google.com/identity/sign-in/web/backend-auth — backend must verify signed ID tokens; do not trust a client-supplied user ID.
6. Google OpenID Connect: https://developers.google.com/identity/openid-connect/openid-connect — use validated ID tokens and a server flow for backend identity.
7. GitHub Docs, GitHub Apps vs OAuth Apps: https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/differences-between-github-apps-and-oauth-apps — GitHub Apps support fine-grained permissions and short-lived tokens.
8. GitHub Docs, choosing a GitHub App: https://docs.github.com/en/apps/creating-github-apps/about-creating-github-apps/deciding-when-to-build-a-github-app — repository selection and read-only permissions.
9. OWASP Authorization Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html — deny by default and validate permissions on every request.
10. Codrops, Podium case study: https://tympanus.net/codrops/2026/06/23/podium-building-a-website-where-running-becomes-storytelling/ — inspiration for narrative motion and restraint, not a normative standard.
11. Codrops, The Spark: https://tympanus.net/codrops/2026/01/09/the-spark-engineering-an-immersive-story-first-web-experience/ — inspiration for story-first interaction.

Sources inform design choices; they do not prove this project has passed an accessibility or security audit.
