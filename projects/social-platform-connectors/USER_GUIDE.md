# ESPC User Guide — 0.3.0

## Requirements
Python 3.11+. Install the optional cryptography dependency:
~~~bash
python -m pip install -e ".[security]"
~~~
For Telegram, a bot token. For Instagram Login, an eligible professional account and a Meta app with the Instagram product and Business Login configured.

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
vault.set_secret("instagram.app_secret", getpass("Meta Instagram app secret: "))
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

## Instagram Login OAuth setup
1. Create/configure a Meta developer app and add the Instagram product with Instagram API using Instagram Login.
2. Configure Business Login in the Meta App Dashboard.
3. Register the exact redirect URI in Business Login settings.
4. Copy the dashboard-generated Embed URL. Use only permissions needed; for the current read-only profile/media connector, request `instagram_business_basic`.
5. Store the app secret in the encrypted vault as `instagram.app_secret`.

The OAuth core does not host a callback server. Your local app, web server or trusted desktop callback handler must receive the redirect and pass the returned state and code to ESPC.

~~~python
from pathlib import Path
from ekta_runtime.instagram_oauth import InstagramLoginOAuth, OAuthStateStore

state_store = OAuthStateStore(Path.home() / ".config" / "ekta" / "instagram-oauth.sqlite3")
oauth = InstagramLoginOAuth.from_vault(
    vault,
    app_id="YOUR_INSTAGRAM_APP_ID",
    redirect_uri="https://your-domain.example/instagram/callback",
    embed_url="PASTE_META_DASHBOARD_EMBED_URL",
    state_store=state_store,
)

authorization_url, state = oauth.begin()
print("Open this URL in a browser:", authorization_url)
# The callback handler receives ?code=...&state=...
result = oauth.complete_callback(state=CALLBACK_STATE, code=CALLBACK_CODE)
print(result)  # user_id, expiry and granted permissions; never the token
~~~
The authorization state is random, stored as a hash, bound to the app ID and exact redirect URI, expires after 10 minutes by default and can be consumed only once. The code exchange and long-lived token exchange happen server-side. The long-lived token and account metadata are stored in the encrypted vault.

## Instagram data API
~~~python
from ekta_runtime.social_connectors import InstagramConnector
instagram = InstagramConnector.from_vault(vault)
print(instagram.get_profile())
print(instagram.list_media())
~~~
The default host is `https://graph.instagram.com` and the default Graph API version is `v27.0`. Legacy Facebook Login can be selected explicitly with `INSTAGRAM_GRAPH_HOST=https://graph.facebook.com`. Instagram methods remain read-only in V0.3.

## Explicit token refresh
~~~python
refresh_result = oauth.refresh_stored_token()
print(refresh_result)  # expires_in and expires_at; no token value
~~~
Refresh is an explicit operation, not a background scheduler. Meta may reject refresh if the token is expired or not yet eligible for refresh. The application must schedule and monitor refresh before expiry.

## Environment fallback
The earlier TELEGRAM_BOT_TOKEN, INSTAGRAM_ACCESS_TOKEN and INSTAGRAM_USER_ID environment variables remain supported. For legacy Facebook Login, set INSTAGRAM_GRAPH_HOST to https://graph.facebook.com. The vault is preferred for local interactive use.

## Local tests
~~~bash
python -m pip install -e ".[dev,security]"
python -m unittest discover -s tests -v
~~~
Tests use local files and fake provider transport. They do not contact Telegram or Meta. Passing unit tests do not prove live credentials, permissions, redirect configuration or account eligibility.

## Android / Termux
Keep EKTA and the vault in Termux private home, not shared storage. Restrict the vault and approval database to the app user. Use getpass or a trusted private input UI; do not paste passphrases into shell commands. Android background execution is not guaranteed. A local callback handler may require an explicit foreground session; no persistent callback daemon is included.

## Recovery and rotation
Back up the encrypted vault file. The passphrase cannot be recovered by EKTA. If lost, create a new vault and re-enter credentials. If a provider token or app secret is exposed, rotate/revoke it through the official provider console and store the replacement. Deleting a vault does not revoke a provider token or Meta app secret.

## Troubleshooting
Missing cryptography: install the security extra. Vault unlock failure: verify passphrase and backup integrity. Missing secret: add the exact secret name. OAuth state failure: restart authorization and use the exact registered redirect URI. OAuth exchange failure: verify app ID/secret, Embed URL, redirect URI and app permissions. ApprovalRejected: grant expired, was consumed, or does not match the exact target/payload/requester. HTTP 401/403: check token and provider permissions. Automatic retries and scheduled refresh are not implemented.
