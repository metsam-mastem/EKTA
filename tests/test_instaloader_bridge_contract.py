from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXTENSION = ROOT / "projects/instagram-content-intelligence/extensions/instaloader-bridge"


def test_plugin_manifest_declares_safe_authentication_lanes():
    manifest = json.loads((EXTENSION / "plugin.json").read_text(encoding="utf-8"))

    assert manifest["plugin_id"] == "ekta.ici.instaloader-bridge"
    assert manifest["authentication"]["preferred"] == "instagram_business_login_oauth"
    assert manifest["authentication"]["password_input"] is False
    assert manifest["authentication"]["browser_cookie_import"] is False
    assert manifest["authentication"]["session_file_import"] is False
    assert manifest["authentication"]["oauth_instaloader_interchange"] is False


def test_plugin_is_deny_by_default_and_does_not_enable_bypass():
    manifest = json.loads((EXTENSION / "plugin.json").read_text(encoding="utf-8"))

    assert manifest["execution"]["default"] == "deny"
    assert manifest["execution"]["human_approval_required"] is True
    assert manifest["network"]["proxy_rotation"] is False
    assert manifest["network"]["stealth_mode"] is False
    assert manifest["network"]["rate_limit_bypass"] is False
    assert manifest["storage"]["commit_media_to_git"] is False
    assert manifest["storage"]["commit_secrets_to_git"] is False


def test_skill_documents_oauth_integration_gap_and_stop_conditions():
    skill = (ROOT / "projects/instagram-content-intelligence/skills/instaloader-profile-intelligence/SKILL.md").read_text(encoding="utf-8")

    assert "complete user-facing callback server" in skill
    assert "Never ask the user to paste an Instagram password" in skill
    assert "RATE_LIMITED" in skill
    assert "PRIVATE_CONTENT" in skill


def test_architecture_dossier_distinguishes_confirmed_and_proposed_components():
    dossier = (EXTENSION / "ARCHITECTURE_REVERSE_ENGINEERING.md").read_text(encoding="utf-8")

    assert "CONFIRMED" in dossier
    assert "EKTA DESIGN" in dossier
    assert "NOT_IMPLEMENTED" in dossier
    assert "OAuth is not a way to authenticate Instaloader" in dossier
