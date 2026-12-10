# ESPC User Guide

## Requirements
Python 3.11+. For Telegram, a bot token. For Instagram, an eligible professional account, configured Meta app, access token, account ID and required permissions.

## Install from EKTA root
~~~bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
~~~
Windows PowerShell activation: .venv\\Scripts\\Activate.ps1.

## Configure credentials
Linux, macOS or Termux:
~~~bash
export TELEGRAM_BOT_TOKEN='replace-with-token'
export INSTAGRAM_ACCESS_TOKEN='replace-with-meta-token'
export INSTAGRAM_USER_ID='replace-with-professional-account-id'
~~~
Windows PowerShell:
~~~powershell
$env:TELEGRAM_BOT_TOKEN = 'replace-with-token'
$env:INSTAGRAM_ACCESS_TOKEN = 'replace-with-meta-token'
$env:INSTAGRAM_USER_ID = 'replace-with-professional-account-id'
~~~
Never put real credentials in source files, Git, issues or screenshots.

## Telegram usage
~~~python
from ekta_runtime.social_connectors import TelegramConnector
telegram = TelegramConnector.from_env()
print(telegram.get_me())
print(telegram.get_updates())
# Real external write: approve only after reviewing target and text.
telegram.send_message(chat_id='YOUR_CHAT_ID', text='Test message', approved=True)
~~~

## Instagram usage
~~~python
from ekta_runtime.social_connectors import InstagramConnector
instagram = InstagramConnector.from_env()
print(instagram.get_profile())
print(instagram.list_media())
~~~
Instagram methods are read-only in V0.1.

## Local tests
~~~bash
python -m pytest tests/test_social_connectors.py -q
~~~
Tests use fake transport and do not contact providers. Passing unit tests do not prove live credentials, permissions or account eligibility.

## Android / Termux
Install Python in Termux, clone EKTA into Termux private home, create the virtual environment and install as above. Keep secrets in the current shell or a private file excluded from Git. Do not put tokens in shared storage or command history. Android background execution is not guaranteed; persistent services need a separate lifecycle design.

## Operation sequence
Create/select provider account and developer application; obtain credentials through official developer consoles; store credentials privately; construct connector; run read-only diagnostics first; review permissions and account identity; inspect exact target and payload before approval; record outcomes without credentials or unnecessary personal data; revoke exposed credentials.

## Troubleshooting
Missing variable: set it in the current process. HTTP 401/403: check token and permissions. Telegram API error: verify bot token and chat access. Instagram API error: verify professional account, app mode, token, permissions and Graph API version. ApprovalRequired: review operation and explicitly approve. Timeout: check network and provider status; automatic retries are not implemented.
