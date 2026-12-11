"""Minimal, local-first Telegram Bot API client for EKTA.

Secrets are read from TELEGRAM_BOT_TOKEN and are never persisted by this module.
Outbound messages require an explicit approved=True argument.
"""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from typing import Any


class TelegramAPIError(RuntimeError):
    """A structured error returned by the Telegram Bot API."""

    def __init__(self, error_code: int | None, description: str) -> None:
        self.error_code = error_code
        self.description = description
        prefix = f"Telegram API error {error_code}" if error_code else "Telegram API error"
        super().__init__(f"{prefix}: {description}")


class TelegramTransportError(RuntimeError):
    """A network or response-format error without credential disclosure."""


class TelegramClient:
    """Synchronous Telegram Bot API client using only Python's standard library."""

    def __init__(self, token: str | None = None, *, timeout: float = 35.0) -> None:
        resolved = token if token is not None else os.environ.get("TELEGRAM_BOT_TOKEN")
        if not resolved or not resolved.strip():
            raise ValueError("Set TELEGRAM_BOT_TOKEN or pass a token explicitly.")
        if any(ch.isspace() for ch in resolved):
            raise ValueError("Telegram bot token must not contain whitespace.")
        if timeout <= 0:
            raise ValueError("timeout must be greater than zero.")
        self._token = resolved.strip()
        self.timeout = timeout

    def _request(self, method: str, payload: dict[str, Any] | None = None, *, request_timeout: float | None = None) -> Any:
        url = f"https://api.telegram.org/bot{self._token}/{method}"
        body = json.dumps(payload or {}).encode("utf-8")
        request = urllib.request.Request(
            url,
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout if request_timeout is None else request_timeout) as response:
                raw = response.read()
        except urllib.error.HTTPError as exc:
            raw = exc.read()
            if not raw:
                raise TelegramTransportError(
                    f"Telegram HTTP request failed with status {exc.code}."
                ) from None
        except (urllib.error.URLError, TimeoutError, OSError):
            raise TelegramTransportError("Could not reach the Telegram Bot API.") from None

        try:
            result = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise TelegramTransportError("Telegram returned an invalid JSON response.") from None

        if not isinstance(result, dict) or "ok" not in result:
            raise TelegramTransportError("Telegram returned an unexpected response shape.")
        if result["ok"] is not True:
            raise TelegramAPIError(result.get("error_code"), str(result.get("description", "Request failed.")))
        return result.get("result")

    def get_me(self) -> dict[str, Any]:
        """Return the bot account metadata."""
        result = self._request("getMe")
        if not isinstance(result, dict):
            raise TelegramTransportError("Telegram getMe returned an unexpected result.")
        return result

    def get_updates(
        self,
        *,
        offset: int | None = None,
        timeout: int = 30,
        allowed_updates: list[str] | None = None,
    ) -> list[dict[str, Any]]:
        """Read pending updates. This method does not store or process them."""
        if not 0 <= timeout <= 50:
            raise ValueError("Telegram long-poll timeout must be between 0 and 50 seconds.")
        payload: dict[str, Any] = {"timeout": timeout}
        if offset is not None:
            payload["offset"] = offset
        if allowed_updates is not None:
            payload["allowed_updates"] = allowed_updates
        result = self._request("getUpdates", payload, request_timeout=max(self.timeout, timeout + 5))
        if not isinstance(result, list):
            raise TelegramTransportError("Telegram getUpdates returned an unexpected result.")
        return result

    def send_message(
        self,
        chat_id: int | str,
        text: str,
        *,
        approved: bool = False,
        parse_mode: str | None = None,
    ) -> dict[str, Any]:
        """Send one message only after the caller explicitly approves it."""
        if approved is not True:
            raise PermissionError("Outbound Telegram messages require approved=True.")
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Message text must not be empty.")
        if len(text) > 4096:
            raise ValueError("Telegram message text must not exceed 4096 characters.")
        payload: dict[str, Any] = {"chat_id": chat_id, "text": text}
        if parse_mode is not None:
            payload["parse_mode"] = parse_mode
        result = self._request("sendMessage", payload)
        if not isinstance(result, dict):
            raise TelegramTransportError("Telegram sendMessage returned an unexpected result.")
        return result
