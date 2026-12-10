# ESPC Security Model — 0.3.0

## Encrypted Credential Vault
The optional security extra provides AES-256-GCM authenticated encryption. A passphrase-derived key uses scrypt (N=16384, r=8, p=1, 32-byte key). Each save uses a fresh 96-bit nonce; the format is versioned and authenticated with fixed AAD. The vault file is written atomically and restricted to owner read/write where supported.

Secret names include telegram.bot_token, instagram.app_secret, instagram.access_token, instagram.user_id, instagram.token_expires_at and instagram.granted_permissions. The passphrase is never written to the vault. The process must obtain it from a trusted local input mechanism. The vault object holds decrypted values in process memory while unlocked. `lock()` clears its in-memory secret mapping and replaces its key reference; Python does not guarantee cryptographic zeroization of previous immutable bytes or strings. This is not an OS hardware-backed keystore; protect the passphrase and device account. Back up the encrypted vault and passphrase separately.

## Approval Ledger
SQLite stores only a hash of the random approval token, operation metadata, payload SHA-256 digest, requester, issue/expiry timestamps and consumption timestamp. Grants expire after at most 900 seconds and are single-use. A grant is bound to provider, account fingerprint, operation, resource, exact payload and requester. Consumption uses an immediate transaction to prevent concurrent reuse. Audit records store issued/consumed events without message content or credentials.

Telegram sendMessage requires an ApprovalLedger and a matching token. The previous boolean approved=True is not an authorization path.

This ledger does not authenticate the requester; requester is an application-supplied identity label. A production multi-user service must authenticate the principal and authorize who can issue grants. Do not expose this local ledger directly as a network authorization service.

## Instagram Business Login OAuth
The app secret remains in CV and is used only by the server-side token exchange. OAuth state is generated randomly; only its SHA-256 hash is persisted, bound to app ID and exact redirect URI, expires after a short interval and is consumed once. State validation occurs before code exchange. The authorization code and short-lived token are not persisted. The long-lived token, Instagram-scoped user ID, expiry and granted permission list are stored in CV.

The dashboard Embed URL and redirect URI must be configured by the operator. ESPC does not host the callback endpoint, manage Meta app review or authenticate a web user. Token endpoint query strings can contain credentials by provider design; do not log request URLs, traces or exceptions. Refresh is explicit; no scheduler exists.

## Provider API modes
Default Instagram Login host: https://graph.instagram.com. Legacy Facebook Login host is allowlisted and must be selected explicitly with INSTAGRAM_GRAPH_HOST=https://graph.facebook.com. Default Graph API version is v27.0 and can be overridden with INSTAGRAM_GRAPH_API_VERSION.

## Remaining controls
No OS hardware-backed keystore, callback HTTP server/UI, authenticated multi-user identity, per-user ACL, remote approval UI, webhook verifier, rate limiter, retry queue, tenant isolation or production deployment. Live provider validation is NOT RUN.
