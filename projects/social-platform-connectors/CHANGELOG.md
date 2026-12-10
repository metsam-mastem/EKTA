# Changelog

## 0.2.0 — 2026-12-10
- Added optional AES-256-GCM SecretVault with scrypt key derivation and atomic file writes.
- Added SQLite ApprovalLedger with payload-bound, expiring, single-use grants and minimal audit events.
- Added Telegram send approval creation and mandatory ledger-token consumption; removed boolean approval as a public authorization path.
- Added connector constructors that load credentials from the unlocked vault.
- Added security-layer unit tests and CI installation of the security extra.
- Live provider validation and workflow result remain pending/NOT RUN until verified.

## 0.1.0 — 2026-12-10
- Added shared HTTPS JSON transport and normalized errors.
- Added environment-based Telegram and Instagram configuration.
- Added Telegram getMe, getUpdates and approval-gated sendMessage.
- Added Instagram professional profile and media-list reads.
- Added architecture, security, user, capability and operations documentation.
- Added deterministic fake-transport unit tests.
