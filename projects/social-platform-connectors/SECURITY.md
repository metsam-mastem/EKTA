# ESPC Security Model — 0.2.0

## Encrypted Credential Vault
The optional security extra provides AES-256-GCM authenticated encryption. A passphrase-derived key uses scrypt (N=16384, r=8, p=1, 32-byte key). Each save uses a fresh 96-bit nonce; the format is versioned and authenticated with fixed AAD. The vault file is written atomically and restricted to owner read/write where supported.

Example secret names:
- telegram.bot_token
- instagram.access_token

The passphrase is never written to the vault. The process must obtain it from a trusted local input mechanism. The vault object holds decrypted values in process memory while unlocked. `lock()` clears its in-memory secret mapping and replaces its key reference; Python does not guarantee cryptographic zeroization of previous immutable bytes or strings. This is not an OS hardware-backed keystore; protect the passphrase and device account. Back up the encrypted vault and passphrase separately.

## Approval Ledger
SQLite stores only a hash of the random approval token, operation metadata, payload SHA-256 digest, requester, issue/expiry timestamps and consumption timestamp. Grants expire after at most 900 seconds and are single-use. A grant is bound to provider, account fingerprint, operation, resource, exact payload and requester. Consumption uses an immediate transaction to prevent concurrent reuse. Audit records store issued/consumed events without message content or credentials.

Telegram sendMessage now requires an ApprovalLedger and a matching token. The previous boolean approved=True is no longer an authorization path.

This ledger does not authenticate the requester; requester is an application-supplied identity label. A production multi-user service must authenticate the principal and authorize who can issue grants. Do not expose this local ledger directly as a network authorization service.

## Credential variables
Legacy environment loading remains available:
- TELEGRAM_BOT_TOKEN
- INSTAGRAM_ACCESS_TOKEN
- INSTAGRAM_USER_ID

Prefer SecretVault for local use. Never commit secrets, passphrases, plaintext exports or live test fixtures.

## Network
Telegram host fixed to https://api.telegram.org. Instagram host fixed to https://graph.facebook.com. HTTPS mandatory; finite timeout; provider errors normalized. Meta access token is sent in an Authorization bearer header rather than URL query parameters. Telegram's official Bot API embeds the bot token in its request path; never log request URLs.

## Remaining controls
No OAuth, refresh-token lifecycle, OS keystore integration, multi-user authentication, per-user ACL, remote approval UI, webhook verifier, rate limiter, retry queue, tenant isolation or production deployment. Live provider validation is NOT RUN.
