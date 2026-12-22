from dataclasses import dataclass

POLICY_VERSION = "1.0"
ALLOWED_READ_ONLY_COMMANDS = frozenset({"python.version"})


@dataclass(frozen=True)
class PolicyDecision:
    allowed: bool
    decision: str
    reason: str
    policy_version: str = POLICY_VERSION


def evaluate_process_request(command_id: object) -> PolicyDecision:
    if not isinstance(command_id, str) or not command_id:
        return PolicyDecision(False, "BLOCK", "A valid command identifier is required.")
    if command_id not in ALLOWED_READ_ONLY_COMMANDS:
        return PolicyDecision(False, "BLOCK", "Command is not registered in the read-only policy.")
    return PolicyDecision(True, "ALLOW", "Registered read-only diagnostic command.")
