from ekta_runtime.agentic_browser import Decision, authorize_action


def test_observation_requires_explicit_capability():
    result = authorize_action("snapshot", granted_capabilities=set(), target="https://example.org")
    assert result.decision is Decision.DENY
    assert "OBSERVE" in result.reason


def test_navigation_is_allowed_with_grant_and_target():
    result = authorize_action(
        "navigate",
        granted_capabilities={"NAVIGATE"},
        target="https://example.org",
    )
    assert result.decision is Decision.ALLOW


def test_navigation_without_target_is_denied():
    result = authorize_action("navigate", granted_capabilities={"NAVIGATE"}, target=None)
    assert result.decision is Decision.DENY


def test_mutation_requires_explicit_approval():
    result = authorize_action(
        "submit",
        granted_capabilities={"MUTATE"},
        target="https://example.org/form",
    )
    assert result.decision is Decision.APPROVAL_REQUIRED


def test_approved_mutation_is_allowed_with_grant_and_target():
    result = authorize_action(
        "submit",
        granted_capabilities={"MUTATE"},
        target="https://example.org/form",
        approved=True,
    )
    assert result.decision is Decision.ALLOW


def test_unknown_action_is_denied():
    result = authorize_action(
        "run_arbitrary_code",
        granted_capabilities={"EXECUTE"},
        target="local-machine",
        approved=True,
    )
    assert result.decision is Decision.DENY


def test_transfer_requires_approval():
    result = authorize_action(
        "download",
        granted_capabilities={"TRANSFER"},
        target="https://example.org/file",
    )
    assert result.decision is Decision.APPROVAL_REQUIRED
