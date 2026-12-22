# Telegram Connector 0.1

**Status:** IMPLEMENTED — local API client foundation; live runtime integration NOT RUN  
**Owner repository:** EKTA  
**Runtime:** Hybrid (local Python client; remote Telegram Bot API)  
**Security mode:** Approval-gated outbound messaging  
**Credential policy:** Local environment only; no token in Git, chat, logs, or project records

## 1. Purpose

Telegram Connector provides a reusable interface between EKTA-compatible local runtimes and a Telegram bot. It uses the official Telegram Bot API over HTTPS and Python's standard library.

## 2. Version 0.1 scope

| Capability | State |
|---|---|
| Bot identity validation (getMe) | Implemented |
| Incoming update retrieval (getUpdates, long polling) | Implemented |
| Outbound text message (sendMessage) | Implemented; explicit approval required |
| Credential loading from environment | Implemented |
| Webhook receiver / public endpoint | Not in scope |
| Persistent message database | Not in scope |
| Automatic replies / autonomous outbound actions | Disabled by design |
| Telegram file download / media processing | Deferred |
| EKTA web UI integration | Deferred |

## 3. Component boundary

- runtime/ekta_runtime/telegram_connector.py: synchronous Bot API client.
- tests/test_telegram_connector.py: deterministic tests using a mocked HTTP boundary.
- USER_GUIDE.md: setup and operating instructions.

The client does not run a background service, persist updates, or create a webhook. The calling application owns polling cadence, update offset persistence, routing, and business logic.

## 4. Security controls

1. The bot token is supplied through TELEGRAM_BOT_TOKEN; it is never a source-code constant.
2. Store the token outside the repository in a user-only configuration directory.
3. Never paste the token into chat, terminal command text, issue reports, screenshots, or commits.
4. Outbound messaging requires the caller to pass approved=True. This is a local API guard, not a human approval UI; applications must obtain approval before invoking it.
5. The client does not log request URLs or token values.
6. Treat message content and updates from Telegram as untrusted input.
7. Do not expose a local polling service to the public internet.

**Credential incident handling:** Any token disclosed in a chat, terminal capture, source file, or Git history must be revoked in BotFather and replaced. A successful getMe only proves that the tested token was valid at that moment; it does not make an exposed token safe to reuse.

## 5. Runtime sequence

    Local application
        |
        | load TELEGRAM_BOT_TOKEN from protected environment
        v
    TelegramClient
        |-- get_me() ------> Telegram Bot API /getMe
        |-- get_updates() -> Telegram Bot API /getUpdates
        |<-- updates --------
        |
        | caller reviews/approves outgoing content
        v
    send_message(..., approved=True)
        |
        v
    Telegram Bot API /sendMessage

## 6. Failure behavior

- Invalid/missing token configuration: ValueError before network access.
- Telegram API rejection: TelegramAPIError with API error code and description.
- Network or malformed response: TelegramTransportError without credential-bearing URL output.
- Unapproved outbound message: PermissionError before network access.
- Invalid polling timeout or message body: ValueError before network access.

## 7. Verification status

The repository test suite includes unit tests for token requirements, getMe, getUpdates, the outbound approval gate, API errors, input limits, and malformed JSON. CI execution is the authoritative verification gate for this branch. A live Telegram round-trip remains NOT RUN until the user configures a rotated token locally.

## 8. Official API reference

- Telegram Bot API: https://core.telegram.org/bots/api
- BotFather: https://t.me/BotFather
