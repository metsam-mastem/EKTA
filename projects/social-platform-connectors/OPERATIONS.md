# ESPC Operations — 0.3.0

## Install
~~~bash
python -m pip install -e ".[dev,security]"
~~~

## Test
Full repository unit suite:
~~~bash
python -m unittest discover -s tests -v
~~~
The canonical EKTA validation workflow also runs repository validators, pytest-based ICI tests, VES tests, frontend validation and graph export.

Unit tests use temporary local files and fake provider transport. They do not contact Telegram or Meta. Real smoke tests are separate. Start with read-only Telegram get_me/get_updates and Instagram get_profile/list_media. A sendMessage test creates a real external side effect and requires a fresh, exact approval grant.

## Instagram Login OAuth
- Configure the Instagram product and Business Login in Meta App Dashboard.
- Register the exact redirect URI and use the dashboard-generated Embed URL.
- Keep the Meta app secret in SecretVault; never in a browser or source file.
- Run begin() to issue a short-lived state and open the returned URL.
- The host application must receive the callback and call complete_callback(state, code).
- State is single-use and bound to app ID and exact redirect URI.
- Token exchange occurs server-side. The long-lived token is persisted to SecretVault.
- Token refresh is explicit. No cron job, scheduler or callback HTTP server is included.
- Do not log authorization codes, access tokens, app secrets, token endpoint URLs or callback query strings.

## Local data
- Encrypted vault: user-selected private path; AES-GCM ciphertext only.
- Approval ledger: user-selected private SQLite path; contains token hashes and operation metadata, not raw approval tokens or message bodies.
- OAuth state database: private SQLite path; contains state hashes, app ID, redirect URI and expiry.
- Back up encrypted vault and passphrase separately. The passphrase is not recoverable.
- Restrict local data files to the operating-system account running EKTA.

## Operational constraints
The vault passphrase is entered by the caller and decrypted secrets reside in process memory while unlocked. Calling lock() clears the vault's in-memory references but cannot guarantee zeroization of immutable Python objects. The local approval ledger does not authenticate requester identity. Do not expose it directly to untrusted clients or as a public multi-tenant endpoint.

Automatic retries, rate-limit scheduling, persistent provider queues and distributed locks are not implemented. Telegram long polling must have a single active update owner per bot token. Instagram token refresh is not scheduled; the host application must monitor token expiry and trigger refresh while the token is eligible.

Before remote deployment add authenticated principals, per-account authorization, KMS/secret manager, approval UI/service, tenant isolation, rate limiting, webhook verification, monitoring, backup and incident response.
