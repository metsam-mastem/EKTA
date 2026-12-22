# ADR-ICI-0002: Android Share Target for local URL intake

- Status: PROPOSED
- Date: 2026-12-10
- Scope: EKTA-ICI Android link capture

## Context

Users commonly share Instagram URLs from the Android Instagram app. Requiring copy/paste into Termux adds friction and makes repeatable capture difficult. A local-first capture path must avoid public hosting, account credentials and remote data transfer.

## Decision

1. Implement an installable Progressive Web App (PWA) using the Web Share Target API.
2. Run the existing EKTA FastAPI runtime on the same Android device, bound to 127.0.0.1.
3. Accept only bounded multipart/form-urlencoded payloads and Instagram URLs normalized by the shared URL parser.
4. Restrict share intake and record inspection to loopback clients; reject cross-origin and cross-site requests.
5. Store only the normalized URL and intake provenance in the local archive; media acquisition remains a separate explicit operation.
6. Keep the PWA shell cacheable, but require the local runtime to be active for POST registration.
7. Do not expose a public endpoint, tunnel, cloud host or account credentials as part of this ADR.

## Alternatives

- Native Android app: more control, but introduces a separate Gradle application and build/signing lifecycle.
- Termux:Tasker / automation plugin: requires additional Android app permissions and configuration.
- Public remote MCP endpoint: enables remote ChatGPT integration but requires a secured host, authentication, deployment approval and a compatible ChatGPT plan/surface.
- Manual URL paste: simplest but creates unnecessary friction.

## Platform behavior and references

Android share integrations may place the shared URL in the `text` or `title` fields rather than the dedicated `url` field. The parser therefore inspects all three fields and validates candidates through the canonical Instagram URL parser. The PWA must be installed before it appears as a system share target.

- Chrome for Developers: https://developer.chrome.com/docs/capabilities/web-apis/web-share-target
- MDN `share_target` manifest reference: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/share_target

## Consequences

- Android Chrome must support Web Share Target and the PWA must be installed.
- Termux runtime must be running on the same device.
- Share Target captures the URL only; it does not prove that Instagram media can be fetched.
- Physical-device acceptance testing is mandatory before marking Android Share Target as PASS.
- Remote ChatGPT access remains a separate integration decision. Current ChatGPT custom MCP connections have plan/workspace and web-surface restrictions; the local stdio server is not directly reachable by the ChatGPT mobile app.
