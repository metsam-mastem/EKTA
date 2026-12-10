# ESPC Architecture

Document ID: EKTA-ESPC-ARCH-0001 | Version: 0.2.0

## Components
- TGC: Telegram Bot API client.
- IGC: Instagram Graph API client.
- SCP: shared HTTPS transport and normalized errors.
- CV: AES-256-GCM encrypted local credential vault; scrypt key derivation.
- APL: SQLite approval ledger with hashed random grants, payload binding, expiry, one-time consumption and minimal audit events.

## Topology
Local client / future CLI or MCP adapter → TGC or IGC → SCP → Official Provider API.
CV supplies credentials to the connector process. APL authorizes exact mutating requests before provider dispatch.

## Request lifecycle
1. Unlock vault with user-supplied passphrase or load environment fallback.
2. Instantiate a connector from the credential source.
3. For reads, validate and dispatch through fixed HTTPS provider host.
4. For writes, construct exact provider/account/operation/resource/payload/requester binding.
5. Issue a short-lived grant only after operator confirmation.
6. Consume the grant transactionally immediately before dispatch.
7. Record issue/consume metadata without storing token, message body or credentials.

## Runtime modes
Local: Python process on workstation or server. Android: Termux private app storage. Remote: not production-ready; requires authenticated identity, secret manager/KMS, tenant isolation, service hardening, monitoring and incident response.

## Extension points
OAuth and token refresh; Telegram webhook and single-owner polling; Instagram publishing, comments, insights and messaging where permitted; OS-backed keystore; authenticated approval service; MCP/REST adapters; rate-limit coordination and idempotency.
