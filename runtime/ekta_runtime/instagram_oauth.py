"""Instagram Business Login OAuth and long-lived token lifecycle."""
from __future__ import annotations

import hashlib
import json
import os
import secrets
import sqlite3
import time
import urllib.error
import urllib.parse
import urllib.request
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Mapping


class OAuthError(RuntimeError):
    """OAuth flow or token endpoint failure."""


class OAuthStateStore:
    """Persistent one-time OAuth state bound to app and exact redirect URI."""

    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(self.path, os.O_CREAT | os.O_RDWR, 0o600)
        os.close(fd)
        try:
            os.chmod(self.path, 0o600)
        except OSError:
            pass
        with self._connect() as db:
            db.execute(
                """CREATE TABLE IF NOT EXISTS oauth_states (
                    state_hash TEXT PRIMARY KEY,
                    app_id TEXT NOT NULL,
                    redirect_uri TEXT NOT NULL,
                    issued_at REAL NOT NULL,
                    expires_at REAL NOT NULL,
                    consumed_at REAL
                )"""
            )

    @contextmanager
    def _connect(self):
        db = sqlite3.connect(self.path, timeout=10, isolation_level=None)
        try:
            yield db
        finally:
            db.close()

    def issue(self, *, app_id: str, redirect_uri: str, ttl_seconds: int = 600) -> str:
        if not app_id.strip() or not redirect_uri.strip():
            raise ValueError("app_id and redirect_uri are required")
        if not isinstance(ttl_seconds, int) or not 60 <= ttl_seconds <= 900:
            raise ValueError("OAuth state TTL must be 60..900 seconds")
        state = secrets.token_urlsafe(32)
        state_hash = hashlib.sha256(state.encode("utf-8")).hexdigest()
        now = time.time()
        with self._connect() as db:
            db.execute(
                "INSERT INTO oauth_states(state_hash,app_id,redirect_uri,issued_at,expires_at) VALUES(?,?,?,?,?)",
                (state_hash, app_id, redirect_uri, now, now + ttl_seconds),
            )
        return state

    def consume(self, state: str, *, app_id: str, redirect_uri: str) -> None:
        if not isinstance(state, str) or not state:
            raise OAuthError("OAuth state is missing")
        digest = hashlib.sha256(state.encode("utf-8")).hexdigest()
        now = time.time()
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute(
                "SELECT * FROM oauth_states WHERE state_hash=?", (digest,)
            ).fetchone()
            if row is None or row[5] is not None or row[4] < now:
                db.execute("ROLLBACK")
                raise OAuthError("OAuth state is invalid, expired or already used")
            if row[1] != app_id or row[2] != redirect_uri:
                db.execute("ROLLBACK")
                raise OAuthError("OAuth state does not match this app and redirect URI")
            updated = db.execute(
                "UPDATE oauth_states SET consumed_at=? WHERE state_hash=? AND consumed_at IS NULL AND expires_at>=?",
                (now, digest, now),
            ).rowcount
            if updated != 1:
                db.execute("ROLLBACK")
                raise OAuthError("OAuth state was already consumed or expired")
            db.execute("COMMIT")


class InstagramLoginOAuth:
    """Server-side Business Login exchange; browser authorization URL is app-configured."""

    AUTH_HOSTS = {"instagram.com", "www.instagram.com"}
    API_TOKEN_URL = "https://api.instagram.com/oauth/access_token"
    GRAPH_BASE_URL = "https://graph.instagram.com"

    def __init__(
        self, *, app_id: str, app_secret: str, redirect_uri: str,
        embed_url: str, vault, state_store: OAuthStateStore,
        timeout_seconds: float = 15.0,
    ):
        if not app_id or not app_id.strip() or not app_secret or not app_secret.strip():
            raise ValueError("Instagram app ID and app secret are required")
        redirect = urllib.parse.urlsplit(redirect_uri)
        if redirect.scheme != "https" and not (
            redirect.scheme == "http" and redirect.hostname in {"localhost", "127.0.0.1"}
        ):
            raise ValueError("redirect_uri must use HTTPS (HTTP is allowed only for localhost)")
        embed = urllib.parse.urlsplit(embed_url)
        if embed.scheme != "https" or embed.hostname not in self.AUTH_HOSTS:
            raise ValueError("embed_url must be an HTTPS Instagram Business Login URL")
        embed_query = dict(urllib.parse.parse_qsl(embed.query, keep_blank_values=True))
        if embed_query.get("client_id") and embed_query["client_id"] != app_id:
            raise ValueError("Business Login Embed URL app ID does not match app_id")
        if embed_query.get("redirect_uri") and embed_query["redirect_uri"] != redirect_uri:
            raise ValueError("Business Login Embed URL redirect URI does not match redirect_uri")
        if not 0 < timeout_seconds <= 60:
            raise ValueError("timeout_seconds must be > 0 and <= 60")
        self.app_id = app_id.strip()
        self.app_secret = app_secret.strip()
        self.redirect_uri = redirect_uri
        self.embed_url = embed_url
        self.vault = vault
        self.state_store = state_store
        self.timeout_seconds = timeout_seconds

    @classmethod
    def from_vault(
        cls, vault, *, app_id: str, redirect_uri: str, embed_url: str,
        state_store: OAuthStateStore, secret_name: str = "instagram.app_secret",
        timeout_seconds: float = 15.0,
    ):
        return cls(
            app_id=app_id, app_secret=vault.get_secret(secret_name),
            redirect_uri=redirect_uri, embed_url=embed_url,
            vault=vault, state_store=state_store,
            timeout_seconds=timeout_seconds,
        )

    def begin(self, *, ttl_seconds: int = 600) -> tuple[str, str]:
        state = self.state_store.issue(
            app_id=self.app_id, redirect_uri=self.redirect_uri, ttl_seconds=ttl_seconds
        )
        parsed = urllib.parse.urlsplit(self.embed_url)
        query = urllib.parse.parse_qsl(parsed.query, keep_blank_values=True)
        query = [(key, value) for key, value in query if key != "state"]
        query.append(("state", state))
        url = urllib.parse.urlunsplit((
            parsed.scheme, parsed.netloc, parsed.path,
            urllib.parse.urlencode(query), parsed.fragment
        ))
        return url, state

    @staticmethod
    def _decode_response(raw: bytes) -> dict[str, Any]:
        try:
            result = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise OAuthError("Instagram OAuth endpoint returned invalid JSON") from None
        if not isinstance(result, dict):
            raise OAuthError("Instagram OAuth endpoint returned an invalid response")
        if "error" in result or "error_message" in result or "error_type" in result:
            raise OAuthError("Instagram OAuth endpoint rejected the request")
        return result

    def _post_form(self, url: str, fields: Mapping[str, str]) -> dict[str, Any]:
        boundary = "----EKTA" + secrets.token_hex(18)
        chunks = []
        for name, value in fields.items():
            chunks.extend([
                f"--{boundary}\r\n".encode(),
                f'Content-Disposition: form-data; name="{name}"\r\n\r\n'.encode(),
                str(value).encode("utf-8"),
                b"\r\n",
            ])
        chunks.append(f"--{boundary}--\r\n".encode())
        request = urllib.request.Request(
            url, data=b"".join(chunks),
            headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout_seconds) as response:
                return self._decode_response(response.read())
        except urllib.error.HTTPError as exc:
            raise OAuthError(f"Instagram OAuth endpoint returned HTTP {exc.code}") from None
        except (urllib.error.URLError, TimeoutError, OSError):
            raise OAuthError("Instagram OAuth request failed") from None

    def _get_json(self, url: str, params: Mapping[str, str]) -> dict[str, Any]:
        query = urllib.parse.urlencode(params)
        request = urllib.request.Request(f"{url}?{query}", method="GET")
        try:
            with urllib.request.urlopen(request, timeout=self.timeout_seconds) as response:
                return self._decode_response(response.read())
        except urllib.error.HTTPError as exc:
            raise OAuthError(f"Instagram token endpoint returned HTTP {exc.code}") from None
        except (urllib.error.URLError, TimeoutError, OSError):
            raise OAuthError("Instagram token request failed") from None

    @staticmethod
    def _unwrap(payload: dict[str, Any]) -> dict[str, Any]:
        data = payload.get("data")
        if isinstance(data, list) and data and isinstance(data[0], dict):
            return data[0]
        return payload

    @staticmethod
    def _expires_in(payload: Mapping[str, Any]) -> int:
        try:
            value = int(payload["expires_in"])
        except (KeyError, TypeError, ValueError):
            raise OAuthError("Instagram token response omitted a valid expires_in") from None
        if value <= 0:
            raise OAuthError("Instagram token response returned an invalid lifetime")
        return value

    def complete_callback(self, *, state: str, code: str, error: str | None = None) -> dict[str, Any]:
        self.state_store.consume(state, app_id=self.app_id, redirect_uri=self.redirect_uri)
        if error:
            raise OAuthError("Instagram authorization was cancelled or rejected")
        if not isinstance(code, str) or not code.strip():
            raise OAuthError("Instagram authorization code is missing")
        short_payload = self._unwrap(self._post_form(
            self.API_TOKEN_URL,
            {
                "client_id": self.app_id,
                "client_secret": self.app_secret,
                "grant_type": "authorization_code",
                "redirect_uri": self.redirect_uri,
                "code": code.strip(),
            },
        ))
        short_token = short_payload.get("access_token")
        user_id = short_payload.get("user_id")
        if not isinstance(short_token, str) or not short_token or user_id is None:
            raise OAuthError("Instagram code exchange omitted access token or user ID")
        long_payload = self._unwrap(self._get_json(
            f"{self.GRAPH_BASE_URL}/access_token",
            {
                "grant_type": "ig_exchange_token",
                "client_secret": self.app_secret,
                "access_token": short_token,
            },
        ))
        long_token = long_payload.get("access_token")
        if not isinstance(long_token, str) or not long_token:
            raise OAuthError("Instagram long-lived token exchange failed")
        expires_in = self._expires_in(long_payload)
        expires_at = int(time.time()) + expires_in
        permissions = short_payload.get("permissions", [])
        if isinstance(permissions, str):
            permissions = [p for p in permissions.split(",") if p]
        stored = {
            "instagram.access_token": long_token,
            "instagram.user_id": str(user_id),
            "instagram.token_expires_at": str(expires_at),
        }
        if isinstance(permissions, list):
            stored["instagram.granted_permissions"] = json.dumps(
                permissions, separators=(",", ":")
            )
        self.vault.set_secrets(stored)
        return {"user_id": str(user_id), "expires_in": expires_in,
                "expires_at": expires_at, "permissions": permissions}

    def refresh_stored_token(self) -> dict[str, Any]:
        current = self.vault.get_secret("instagram.access_token")
        payload = self._unwrap(self._get_json(
            f"{self.GRAPH_BASE_URL}/refresh_access_token",
            {"grant_type": "ig_refresh_token", "access_token": current},
        ))
        token = payload.get("access_token")
        if not isinstance(token, str) or not token:
            raise OAuthError("Instagram token refresh failed")
        expires_in = self._expires_in(payload)
        expires_at = int(time.time()) + expires_in
        self.vault.set_secrets({"instagram.access_token": token, "instagram.token_expires_at": str(expires_at)})
        return {"expires_in": expires_in, "expires_at": expires_at}
