# ESPC Operations

ESPC V0.2 requires Python 3.11. The connector transport uses the Python standard library. The optional encrypted vault requires the `security` extra.

## Install and test

```bash
python -m pip install -e ".[dev,security]"
python -m pytest tests/test_social_connectors.py tests/test_social_security.py -q
```

Full repository validation runs through GitHub Actions.

Unit tests use fake provider transport and temporary local vault/ledger files. They do not contact Instagram or Telegram. Start live smoke tests with read-only Telegram `get_me` / `get_updates` and Instagram `get_profile` / `list_media`. A `sendMessage` test is a real external side effect and requires a fresh operation-bound approval.

## Local data

Keep vault and approval ledger under private application storage. Restrict filesystem permissions, protect backups, and never commit these files. Back up the encrypted vault only with an explicit backup policy; the passphrase must be stored separately.

## Runtime limitations

Automatic retries, rate-limit scheduling, persistent queues, webhook workers and distributed locks are not implemented. Telegram long polling must have a single active update owner per bot token.

Do not deploy as a public multi-tenant endpoint. Before remote deployment add authenticated identities, tenant isolation, remote key management, rate limiting, webhook verification, monitoring, backup and incident response.
