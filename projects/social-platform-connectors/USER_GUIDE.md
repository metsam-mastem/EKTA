# ESPC User Guide — 0.2.0

## Requirements
Python 3.11+. Install the optional cryptography dependency for the encrypted vault:
~~~bash
python -m pip install -e ".[security]"
~~~
For Telegram, a bot token. For Instagram, an eligible professional account, configured Meta app, access token, account ID and required permissions.

## Initialize and unlock the local vault
~~~python
from getpass import getpass
from pathlib import Path
from ekta_runtime.security import SecretVault

vault_path = Path.home() / ".config" / "ekta" / "social.vault"
passphrase = getpass("Vault passphrase: ")
if vault_path.exists():
    vault = SecretVault.unlock(vault_path, passphrase)
else:
    vault = SecretVault.create(vault_path, passphrase)

vault.set_secret("telegram.bot_token", getpass("Telegram bot token: "))
vault.set_secret("instagram.access_token", getpass("Meta access token: "))
~~~
Use a unique passphrase of at least 12 characters. Do not put it in source code, shell history, environment dumps, Git or screenshots. Store the encrypted vault and passphrase separately. Unlocking the vault loads its contents into process memory. Call `vault.lock()` when finished; this clears the vault's in-memory references, but Python cannot guarantee cryptographic zeroization of all prior memory copies.

## Telegram: read operations
~~~python
from ekta_runtime.social_connectors import TelegramConnector
telegram = TelegramConnector.from_vault(vault)
print(telegram.get_me())
print(telegram.get_updates())
~~~

## Telegram: approve and send one message
The following code issues a grant for one exact target and payload, then consumes it. In a production UI, show the target and full message to the operator and obtain confirmation before calling create_send_approval.
~~~python
from ekta_runtime.security import ApprovalLedger
from pathlib import Path

ledger = ApprovalLedger(Path.home() / ".config" / "ekta" / "approvals.sqlite3")
requester = "local-operator"
chat_id = "YOUR_CHAT_ID"
message = "Test message"

approval_token = telegram.create_send_approval(
    ledger, chat_id=chat_id, text=message,
    requester=requester, ttl_seconds=120
)
telegram.send_message(
    chat_id=chat_id, text=message,
    approval_ledger=ledger, approval_token=approval_token,
    requester=requester
)
~~~
The token is single-use, expires within 15 minutes maximum, and cannot be reused for a different account, recipient, message or requester. The requester string is not authentication; this local implementation assumes a trusted local caller.

## Instagram: read operations
~~~python
from ekta_runtime.social_connectors import InstagramConnector
instagram = InstagramConnector.from_vault(vault, user_id="YOUR_PRO_ACCOUNT_ID")
print(instagram.get_profile())
print(instagram.list_media())
~~~
Instagram methods remain read-only in V0.2.

## Environment fallback
The earlier TELEGRAM_BOT_TOKEN, INSTAGRAM_ACCESS_TOKEN and INSTAGRAM_USER_ID environment variables remain supported. The vault is preferred for local interactive use.

## Local tests
~~~bash
python -m pip install -e ".[dev,security]"
python -m pytest tests/test_social_connectors.py tests/test_social_security.py -q
~~~
Tests use local files and fake provider transport. They do not contact Telegram or Meta. Passing unit tests do not prove live credentials, permissions or account eligibility.

## Android / Termux
Keep EKTA and the vault in Termux private home, not shared storage. Restrict the vault and approval database to the app user. Use getpass or a trusted private input UI; do not paste passphrases into shell commands. Android background execution is not guaranteed.

## Recovery and rotation
Back up the encrypted vault file. The passphrase cannot be recovered by EKTA. If lost, create a new vault and re-enter credentials. If a provider token is exposed, revoke it through the official provider console and store the replacement. Deleting a vault does not revoke the provider token.

## Troubleshooting
Missing cryptography: install the security extra. Vault unlock failure: verify passphrase and backup integrity. Missing secret: add the exact secret name. ApprovalRejected: grant expired, was consumed, or does not match the exact target/payload/requester. HTTP 401/403: check token and provider permissions. Automatic retries are not implemented.
