import tempfile
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from ekta_runtime.instagram_oauth import InstagramLoginOAuth, OAuthStateStore, OAuthError
from ekta_runtime.security import SecretVault


class OAuthStateStoreTests(unittest.TestCase):
    def test_state_is_bound_to_app_and_redirect_and_consumed_once(self):
        with tempfile.TemporaryDirectory() as directory:
            store = OAuthStateStore(Path(directory) / "oauth.sqlite3")
            state = store.issue(app_id="app-1", redirect_uri="https://localhost/callback")
            store.consume(state, app_id="app-1", redirect_uri="https://localhost/callback")
            with self.assertRaises(OAuthError):
                store.consume(state, app_id="app-1", redirect_uri="https://localhost/callback")

    def test_state_cannot_be_consumed_for_different_redirect_uri(self):
        with tempfile.TemporaryDirectory() as directory:
            store = OAuthStateStore(Path(directory) / "oauth.sqlite3")
            state = store.issue(app_id="app-1", redirect_uri="https://localhost/callback")
            with self.assertRaises(OAuthError):
                store.consume(state, app_id="app-1", redirect_uri="https://evil.example/callback")
            store.consume(state, app_id="app-1", redirect_uri="https://localhost/callback")


class FakeInstagramOAuth(InstagramLoginOAuth):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.form_calls = []
        self.get_calls = []

    def _post_form(self, url, fields):
        self.form_calls.append((url, fields))
        return {"access_token": "short-lived-token", "user_id": "17840000000000001",
                "permissions": ["instagram_business_basic"]}

    def _get_json(self, url, params):
        self.get_calls.append((url, params))
        if url.endswith("/access_token"):
            return {"access_token": "long-lived-token", "token_type": "bearer", "expires_in": 5184000}
        if url.endswith("/refresh_access_token"):
            return {"access_token": "refreshed-token", "token_type": "bearer", "expires_in": 5184000}
        raise AssertionError("Unexpected token endpoint")


class InstagramOAuthFlowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.vault = SecretVault.create(self.root / "vault.json", "a sufficiently long passphrase")
        self.states = OAuthStateStore(self.root / "oauth.sqlite3")
        self.oauth = FakeInstagramOAuth(
            app_id="123456789",
            app_secret="private-app-secret",
            redirect_uri="https://localhost:8765/instagram/callback",
            embed_url="https://www.instagram.com/oauth/authorize?client_id=123456789&response_type=code",
            vault=self.vault,
            state_store=self.states,
        )

    def tearDown(self):
        self.vault.lock()
        self.temp.cleanup()

    def test_constructor_rejects_embed_url_for_different_app(self):
        with self.assertRaises(ValueError):
            FakeInstagramOAuth(
                app_id="different-app",
                app_secret="private-app-secret",
                redirect_uri="https://localhost:8765/instagram/callback",
                embed_url="https://www.instagram.com/oauth/authorize?client_id=123456789",
                vault=self.vault,
                state_store=self.states,
            )

    def test_oauth_client_loads_app_secret_from_vault(self):
        self.vault.set_secret("instagram.app_secret", "vaulted-app-secret")
        client = InstagramLoginOAuth.from_vault(
            self.vault, app_id="123456789",
            redirect_uri="https://localhost:8765/instagram/callback",
            embed_url="https://www.instagram.com/oauth/authorize?client_id=123456789",
            state_store=self.states,
        )
        self.assertEqual(client.app_secret, "vaulted-app-secret")

    def test_begin_uses_configured_embed_url_and_random_state(self):
        url, state = self.oauth.begin()
        query = parse_qs(urlsplit(url).query)
        self.assertEqual(query["state"], [state])
        self.assertEqual(query["client_id"], ["123456789"])
        self.assertNotIn("private-app-secret", url)

    def test_callback_exchanges_code_and_stores_only_long_lived_token(self):
        url, state = self.oauth.begin()
        result = self.oauth.complete_callback(state=state, code="one-time-code")
        self.assertEqual(result["user_id"], "17840000000000001")
        self.assertEqual(self.vault.get_secret("instagram.access_token"), "long-lived-token")
        self.assertEqual(self.vault.get_secret("instagram.user_id"), "17840000000000001")
        self.assertNotIn("access_token", result)
        self.assertEqual(self.oauth.form_calls[0][1]["code"], "one-time-code")
        self.assertEqual(self.oauth.form_calls[0][1]["client_secret"], "private-app-secret")
        self.assertEqual(self.oauth.get_calls[0][1]["grant_type"], "ig_exchange_token")
        with self.assertRaises(OAuthError):
            self.oauth.complete_callback(state=state, code="one-time-code")

    def test_refresh_rotates_vault_token(self):
        self.vault.set_secret("instagram.access_token", "old-long-lived-token")
        self.vault.set_secret("instagram.user_id", "17840000000000001")
        result = self.oauth.refresh_stored_token()
        self.assertEqual(result["expires_in"], 5184000)
        self.assertEqual(self.vault.get_secret("instagram.access_token"), "refreshed-token")
        self.assertEqual(self.oauth.get_calls[-1][1]["grant_type"], "ig_refresh_token")

    def test_invalid_state_does_not_exchange_code(self):
        with self.assertRaises(OAuthError):
            self.oauth.complete_callback(state="forged-state", code="one-time-code")
        self.assertEqual(self.oauth.form_calls, [])


if __name__ == "__main__":
    unittest.main()
