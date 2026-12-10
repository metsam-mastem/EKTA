# ESPC Operations — 0.2.0

## Install
~~~bash
python -m pip install -e ".[dev,security]"
~~~

## Test
Focused:
~~~bash
python -m pytest tests/test_social_connectors.py tests/test_social_security.py -q
~~~
Full:
~~~bash
python -m pytest -q
~~~

Unit tests use temporary local files and fake provider transport. Real smoke tests are separate. Start with read-only Telegram get_me/get_updates and Instagram get_profile/list_media. A sendMessage test creates a real external side effect and requires a fresh, exact approval grant.

## Local data
- Encrypted vault: user-selected private path; AES-GCM ciphertext only.
- Approval ledger: user-selected private SQLite path; contains token hashes and operation metadata, not raw approval tokens or message bodies.
- Back up encrypted vault and passphrase separately. The passphrase is not recoverable.
- Restrict local data files to the operating-system account running EKTA.

## Operational constraints
The vault passphrase is entered by the caller and decrypted secrets reside in process memory while unlocked. The local approval ledger does not authenticate requester identity. Do not expose it directly to untrusted clients or as a public multi-tenant endpoint.

Automatic retries, rate-limit scheduling, persistent provider queues and distributed locks are not implemented. Telegram long polling must have a single active update owner per bot token.

Before remote deployment add authenticated principals, per-account authorization, KMS/secret manager, approval UI/service, tenant isolation, rate limiting, webhook verification, monitoring, backup and incident response.
