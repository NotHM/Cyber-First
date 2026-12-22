"""Unit 12 Student Lab — Ordered ACLs, Shadow Detection, NAT/PAT & SDN REST Check."""


def evaluate_acl(packet: dict, rules: list[dict]) -> dict[str, object]:
    """Evaluate ordered ACL rules (first-match wins, implicit deny at end) with wildcard/CIDR matching."""
    raise NotImplementedError("TODO: Implement ordered first-match ACL evaluator.")


def detect_shadowed_acl_rules(rules: list[dict]) -> list[int]:
    """Return 0-based indices of rules completely shadowed by an earlier broader rule."""
    raise NotImplementedError("TODO: Implement ACL shadow-rule detector.")


def translate_nat_pat(inside_local: str, inside_port: int, public_ip: str, table: dict) -> str:
    """Translate private (ip, port) to mapped public_ip:translated_port deterministically."""
    raise NotImplementedError("TODO: Implement PAT overload translation tracker.")
