"""Local-first, approval-gated clients for official social platform APIs."""
from __future__ import annotations
import hashlib, json, os, urllib.error, urllib.parse, urllib.request
from dataclasses import dataclass
from typing import Any, Mapping

from .security import ApprovalLedger

class ConnectorError(RuntimeError): pass
class ConfigurationError(ConnectorError): pass
class ApprovalRequired(ConnectorError): pass
class ProviderAPIError(ConnectorError): pass
class TransportError(ConnectorError): pass

@dataclass(frozen=True)
class ConnectorConfig:
    timeout_seconds: float = 15.0
    def __post_init__(self):
        if not 0 < self.timeout_seconds <= 60:
            raise ConfigurationError("timeout_seconds must be > 0 and <= 60")

class _JsonHTTPClient:
    def __init__(self, base_url: str, config: ConnectorConfig | None = None):
        if not base_url.startswith("https://"): raise ConfigurationError("HTTPS is required")
        self._base_url, self._config = base_url.rstrip("/"), config or ConnectorConfig()
    def _request(self, method: str, path: str, *, headers: Mapping[str,str] | None = None,
                 params: Mapping[str,Any] | None = None, data: Mapping[str,Any] | None = None):
        if path.startswith("/") or "://" in path or ".." in path: raise ConfigurationError("Provider path must be relative")
        query=urllib.parse.urlencode({k:v for k,v in (params or {}).items() if v is not None})
        url=f"{self._base_url}/{path}"+(f"?{query}" if query else "")
        body=urllib.parse.urlencode(data).encode() if data is not None else None
        req=urllib.request.Request(url,data=body,headers=dict(headers or {}),method=method)
        try:
            with urllib.request.urlopen(req,timeout=self._config.timeout_seconds) as response: raw=response.read()
        except urllib.error.HTTPError as exc: raise ProviderAPIError(f"Provider returned HTTP {exc.code}") from None
        except (urllib.error.URLError,TimeoutError,OSError): raise TransportError("Provider request failed") from None
        try: result=json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError,json.JSONDecodeError): raise TransportError("Provider returned invalid JSON") from None
        if not isinstance(result,dict): raise TransportError("Provider response must be a JSON object")
        return result

class TelegramConnector(_JsonHTTPClient):
    BASE_URL="https://api.telegram.org"
    def __init__(self,token:str,config:ConnectorConfig|None=None):
        if not token or not token.strip() or "/" in token: raise ConfigurationError("A valid Telegram bot token is required")
        self._token=token.strip()
        super().__init__(self.BASE_URL,config)
    @classmethod
    def from_env(cls,config=None):
        token=os.environ.get("TELEGRAM_BOT_TOKEN")
        if not token: raise ConfigurationError("TELEGRAM_BOT_TOKEN is not configured")
        return cls(token,config)
    def _call(self,method,*,params=None,data=None,approved=False):
        if method not in {"getMe","getUpdates","sendMessage"}: raise ConfigurationError("Telegram method is not enabled")
        if method=="sendMessage" and not approved: raise ApprovalRequired("sendMessage requires explicit approval")
        result=self._request("POST" if data is not None else "GET",f"bot{self._token}/{method}",params=params,data=data)
        if result.get("ok") is not True: raise ProviderAPIError("Telegram API reported an unsuccessful operation")
        return result
    @property
    def account_fingerprint(self):
        return hashlib.sha256(self._token.encode("utf-8")).hexdigest()
    @classmethod
    def from_vault(cls, vault, *, secret_name: str = "telegram.bot_token",
                   config: ConnectorConfig | None = None):
        return cls(vault.get_secret(secret_name), config)
    def get_me(self): return self._call("getMe")
    def get_updates(self,*,offset:int|None=None,timeout:int=0):
        if not 0<=timeout<=50: raise ConfigurationError("Telegram long-poll timeout must be 0..50")
        return self._call("getUpdates",params={"offset":offset,"timeout":timeout})
    def create_send_approval(self, ledger: ApprovalLedger, *, chat_id: str | int,
                             text: str, requester: str, ttl_seconds: int = 120) -> str:
        if not str(chat_id).strip() or not text.strip():
            raise ConfigurationError("chat_id and text are required")
        if len(text) > 4096:
            raise ConfigurationError("Telegram message exceeds 4096 characters")
        payload = {"chat_id": chat_id, "text": text}
        return ledger.issue(
            provider="telegram", account_id=self.account_fingerprint,
            operation="sendMessage", resource=f"chat:{chat_id}",
            payload=payload, requester=requester, ttl_seconds=ttl_seconds,
        )
    def send_message(self, *, chat_id: str | int, text: str,
                     approval_ledger: ApprovalLedger | None = None,
                     approval_token: str | None = None, requester: str | None = None):
        if not str(chat_id).strip() or not text.strip():
            raise ConfigurationError("chat_id and text are required")
        if len(text) > 4096:
            raise ConfigurationError("Telegram message exceeds 4096 characters")
        if approval_ledger is None or not approval_token or not requester:
            raise ApprovalRequired("A scoped, unexpired, single-use approval is required")
        payload = {"chat_id": chat_id, "text": text}
        approval_ledger.consume(
            approval_token, provider="telegram", account_id=self.account_fingerprint,
            operation="sendMessage", resource=f"chat:{chat_id}",
            payload=payload, requester=requester,
        )
        return self._call("sendMessage", data=payload, approved=True)

class InstagramConnector(_JsonHTTPClient):
    BASE_URL="https://graph.instagram.com"
    ALLOWED_HOSTS={"https://graph.instagram.com","https://graph.facebook.com"}
    def __init__(self,access_token:str,user_id:str,*,api_version: str | None = None,
                 api_host: str | None = None,config:ConnectorConfig|None=None):
        if not access_token or not access_token.strip(): raise ConfigurationError("A Meta access token is required")
        if not user_id or not user_id.strip() or "/" in user_id: raise ConfigurationError("Instagram professional account ID is required")
        api_version = api_version or os.environ.get("INSTAGRAM_GRAPH_API_VERSION", "v27.0")
        api_host = api_host or os.environ.get("INSTAGRAM_GRAPH_HOST", self.BASE_URL)
        if api_host not in self.ALLOWED_HOSTS:
            raise ConfigurationError("Instagram Graph API host is not allowlisted")
        if not api_version.startswith("v") or not api_version[1:].replace(".","").isdigit(): raise ConfigurationError("Invalid Graph API version")
        self._access_token,self._user_id,self._api_version=access_token.strip(),user_id.strip(),api_version
        super().__init__(api_host,config)
    @classmethod
    def from_env(cls,config=None):
        token,user_id=os.environ.get("INSTAGRAM_ACCESS_TOKEN"),os.environ.get("INSTAGRAM_USER_ID")
        if not token or not user_id: raise ConfigurationError("INSTAGRAM_ACCESS_TOKEN and INSTAGRAM_USER_ID are required")
        return cls(token,user_id,config=config)
    def _graph_get(self,path,*,fields,limit=None):
        result=self._request("GET",f"{self._api_version}/{path}",headers={"Authorization": f"Bearer {self._access_token}"},params={"fields":fields,"limit":limit})
        if "error" in result: raise ProviderAPIError("Instagram Graph API reported an unsuccessful operation")
        return result
    @classmethod
    def from_vault(cls, vault, *, user_id: str | None = None,
                   secret_name: str = "instagram.access_token",
                   api_version: str | None = None, api_host: str | None = None,
                   config: ConnectorConfig | None = None):
        resolved_user_id = user_id or vault.get_secret("instagram.user_id")
        return cls(vault.get_secret(secret_name), resolved_user_id,
                   api_version=api_version, api_host=api_host, config=config)
    def get_profile(self): return self._graph_get(self._user_id,fields="id,username,account_type,media_count")
    def list_media(self,*,limit:int=25):
        if not 1<=limit<=100: raise ConfigurationError("Instagram media page size must be 1..100")
        return self._graph_get(f"{self._user_id}/media",fields="id,caption,media_type,media_url,permalink,timestamp",limit=limit)
