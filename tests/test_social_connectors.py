import os, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from ekta_runtime.security import ApprovalLedger, ApprovalRejected, SecretVault
from ekta_runtime.social_connectors import ApprovalRequired, ConfigurationError, ConnectorConfig, InstagramConnector, ProviderAPIError, TelegramConnector

class FakeTelegram(TelegramConnector):
    def __init__(self): super().__init__("123456:fake-token"); self.calls=[]
    def _request(self,method,path,**kwargs): self.calls.append((method,path,kwargs)); return {"ok":True,"result":{"id":1}}
class FakeInstagram(InstagramConnector):
    def __init__(self): super().__init__("fake-meta-token","123456789"); self.calls=[]
    def _request(self,method,path,**kwargs): self.calls.append((method,path,kwargs)); return {"id":"123456789","username":"demo"}

class SocialConnectorTests(unittest.TestCase):
    def test_telegram_read_methods(self):
        c=FakeTelegram(); self.assertTrue(c.get_me()["ok"]); self.assertTrue(c.get_updates()["ok"])
        self.assertEqual(c.calls[0][1],"bot123456:fake-token/getMe")
    def test_telegram_write_requires_scoped_single_use_approval(self):
        c=FakeTelegram()
        with tempfile.TemporaryDirectory() as directory:
            ledger=ApprovalLedger(Path(directory)/"approvals.sqlite3")
            with self.assertRaises(ApprovalRequired):
                c.send_message(chat_id=42,text="hello",approval_ledger=ledger,requester="operator")
            token=c.create_send_approval(ledger,chat_id=42,text="hello",requester="operator")
            with self.assertRaises(ApprovalRejected):
                c.send_message(chat_id=43,text="hello",approval_ledger=ledger,approval_token=token,requester="operator")
            c.send_message(chat_id=42,text="hello",approval_ledger=ledger,approval_token=token,requester="operator")
            self.assertEqual(c.calls[0][0],"POST")
            with self.assertRaises(ApprovalRejected):
                c.send_message(chat_id=42,text="hello",approval_ledger=ledger,approval_token=token,requester="operator")
    def test_telegram_validates_input_and_method(self):
        c=FakeTelegram()
        with self.assertRaises(ConfigurationError): c.send_message(chat_id=42,text=" ")
        with self.assertRaises(ConfigurationError): c.get_updates(timeout=51)
        with self.assertRaises(ConfigurationError): c._call("deleteWebhook")
    def test_instagram_read_methods(self):
        c=FakeInstagram(); self.assertEqual(c._base_url,"https://graph.instagram.com"); self.assertEqual(c.get_profile()["username"],"demo")
        c.list_media(limit=10); self.assertEqual(c.calls[1][1],"v27.0/123456789/media")
        self.assertEqual(c.calls[1][2]["params"]["limit"],10)
        self.assertEqual(c.calls[0][2]["headers"]["Authorization"],"Bearer fake-meta-token")
        self.assertNotIn("access_token",c.calls[0][2]["params"])
    def test_connectors_load_credentials_from_vault(self):
        with tempfile.TemporaryDirectory() as directory:
            vault=SecretVault.create(Path(directory)/"vault.json","a sufficiently long passphrase")
            vault.set_secret("telegram.bot_token","123456:from-vault")
            vault.set_secret("instagram.access_token","meta-token-from-vault")
            telegram=TelegramConnector.from_vault(vault)
            vault.set_secret("instagram.user_id","998877")
            instagram=InstagramConnector.from_vault(vault)
            self.assertEqual(telegram._token,"123456:from-vault")
            self.assertEqual(instagram._access_token,"meta-token-from-vault")
            self.assertEqual(instagram._user_id,"998877")
    def test_instagram_host_is_allowlisted(self):
        with self.assertRaises(ConfigurationError):
            InstagramConnector("token", "123", api_host="https://attacker.example")
        legacy = InstagramConnector("token", "123", api_host="https://graph.facebook.com")
        self.assertEqual(legacy._base_url, "https://graph.facebook.com")
    def test_instagram_page_size(self):
        with self.assertRaises(ConfigurationError): FakeInstagram().list_media(limit=0)
    def test_environment_configuration(self):
        with patch.dict(os.environ,{"TELEGRAM_BOT_TOKEN":"123:abc"}): self.assertIsInstance(TelegramConnector.from_env(),TelegramConnector)
        with patch.dict(os.environ,{"INSTAGRAM_ACCESS_TOKEN":"meta","INSTAGRAM_USER_ID":"99"}): self.assertIsInstance(InstagramConnector.from_env(),InstagramConnector)
        with patch.dict(os.environ,{},clear=True):
            with self.assertRaises(ConfigurationError): TelegramConnector.from_env()
            with self.assertRaises(ConfigurationError): InstagramConnector.from_env()
    def test_timeout_bounds(self):
        with self.assertRaises(ConfigurationError): ConnectorConfig(timeout_seconds=0)
        with self.assertRaises(ConfigurationError): ConnectorConfig(timeout_seconds=61)
    def test_provider_error_does_not_echo_token(self):
        class Failing(TelegramConnector):
            def _request(self,method,path,**kwargs): raise ProviderAPIError("Provider returned HTTP 401")
        with self.assertRaises(ProviderAPIError) as caught: Failing("123456:secret-token").get_me()
        self.assertNotIn("secret-token",str(caught.exception))

if __name__=="__main__": unittest.main()
