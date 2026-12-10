# ESPC Operations

V0.1 requires Python 3.11 and uses the Python standard library for connector transport. No daemon, scheduler, database or container is required.

Focused tests:
~~~bash
python -m pytest tests/test_social_connectors.py -q
~~~
Full suite:
~~~bash
python -m pytest -q
~~~

Unit tests use fake transport. Real smoke tests are separate. Start with read-only Telegram get_me/get_updates and Instagram get_profile/list_media. A sendMessage test is a real external side effect and requires operator approval.

Automatic retries, rate-limit scheduling, persistent queues and distributed locks are not implemented. Telegram long polling must have a single active update owner per bot token.

Do not deploy as a public multi-tenant endpoint. Before remote deployment add authentication, account isolation, encrypted secret storage, approval records, audit logging, rate limiting, webhook verification, monitoring, backup and incident response.
