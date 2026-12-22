# ESPC Architecture

Document ID: EKTA-ESPC-ARCH-0001 | Version: 0.3.0

## Components
- TGC: Telegram Bot API client.
- IGC: Instagram Graph API client; Instagram Login host is the default, with explicit Facebook Login host compatibility.
- SCP: shared HTTPS transport and normalized errors.
- CV: AES-256-GCM encrypted local credential vault; scrypt key derivation.
- APL: SQLite approval ledger with hashed random grants, payload binding, expiry, one-time consumption and minimal audit events.
- ILO: Instagram Business Login OAuth core with persistent one-time state, code exchange, long-lived token exchange and refresh.

## Topology
Local client / future CLI or MCP adapter → TGC or IGC → SCP → Official Provider API.
CV supplies credentials to the connector process. APL authorizes exact mutating requests before provider dispatch. ILO exchanges authorization results and stores the long-lived token bundle in CV.

## Instagram Login lifecycle
1. Operator configures Instagram product and Business Login in Meta App Dashboard.
2. Operator registers exact redirect URI and copies the dashboard-generated Embed URL.
3. ILO creates a random state value and persists only its hash, bound to app ID and redirect URI.
4. Client opens the returned Embed URL with the state parameter.
5. Application callback receives state and authorization code.
6. ILO validates and consumes state once, exchanges the code for a short-lived token, then exchanges that token for a long-lived token.
7. ILO stores access token, Instagram-scoped user ID, expiry and granted permissions in CV.
8. Refresh is an explicit operation; no scheduler is included.

The callback HTTP server, browser UX, app registration, app review and permission approval are application/operator responsibilities.

## Request lifecycle
Unlock vault; instantiate connector; validate provider request; for writes, create an exact operation binding; issue grant only after operator confirmation; consume grant transactionally immediately before dispatch; record issue/consume metadata without storing token, message body or credentials.

## Runtime modes
Local: Python process on workstation or server. Android: Termux private app storage. Remote: not production-ready; requires authenticated identity, secret manager/KMS, tenant isolation, service hardening, monitoring and incident response.

## Extension points
Telegram webhook and single-owner polling; Instagram publishing, comments, insights and messaging where permitted; OS-backed keystore; authenticated approval service; MCP/REST adapters; rate-limit coordination and idempotency; callback server and scheduled token refresh.
