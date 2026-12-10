# Changelog

## 0.3.0 — 2026-12-10
- Added Instagram Business Login OAuth core using the dashboard-configured Embed URL.
- Added persistent, hashed, one-time OAuth state bound to app ID and exact redirect URI.
- Added multipart authorization-code exchange and long-lived token exchange.
- Added explicit long-lived token refresh and atomic credential bundle persistence in SecretVault.
- Added default Instagram Login Graph API host graph.instagram.com and current Graph API version v27.0; retained allowlisted graph.facebook.com legacy mode.
- Added OAuth lifecycle tests using fake provider transport.
- Callback hosting, scheduler, live provider validation and CI result remain NOT RUN/pending verification.

## 0.2.0 — 2026-12-10
- Added optional AES-256-GCM SecretVault with scrypt key derivation and atomic file writes.
- Added SQLite ApprovalLedger with payload-bound, expiring, single-use grants and minimal audit events.
- Added Telegram send approval creation and mandatory ledger-token consumption; removed boolean approval as a public authorization path.
- Added connector constructors that load credentials from the unlocked vault.
- Added security-layer unit tests and CI installation of the security extra.

## 0.1.0 — 2026-12-10
- Added shared HTTPS JSON transport and normalized errors.
- Added environment-based Telegram and Instagram configuration.
- Added Telegram getMe, getUpdates and approval-gated sendMessage.
- Added Instagram professional profile and media-list reads.
- Added architecture, security, user, capability and operations documentation.
- Added deterministic fake-transport unit tests.
