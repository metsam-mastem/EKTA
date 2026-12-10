# ESPC Security Model

## Credential variables
- Telegram: TELEGRAM_BOT_TOKEN
- Instagram: INSTAGRAM_ACCESS_TOKEN and INSTAGRAM_USER_ID

The library reads secrets at runtime and does not return or log them. Environment variables are a bootstrap mechanism, not a production vault. Use an OS secret facility or dedicated secret manager for production.

## Approval
All write operations require approved=True at the call site. This V0.1 gate is a minimal local safety control, not cryptographic authorization. A production service must use authenticated, scoped, expiring, one-time approval records bound to provider, account, operation, resource, payload hash and requester.

## Network
Telegram host fixed to https://api.telegram.org. Instagram host fixed to https://graph.facebook.com. HTTPS mandatory; arbitrary caller URLs rejected. Finite timeout. Provider errors normalized to avoid exposing Telegram token-bearing request URLs.

## Operational controls
Use dedicated test accounts; grant least privilege; restrict host access; never expose environment dumps; rotate exposed credentials; keep logs free of tokens and unnecessary personal data. Webhook ingress must add TLS, secret/signature validation and replay protection before use.

## V0.1 gaps
No encrypted vault, OAuth, token refresh, webhook verifier, durable audit store, per-user ACL, rate limiter, retry queue, tenant isolation or production approval ledger. Do not expose this library as a public multi-user service.
