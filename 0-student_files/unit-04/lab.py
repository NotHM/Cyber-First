"""Unit 04 Student Lab — Strict Bash Linter, Regex IOC Extractor & Password Policy."""


def lint_bash_script(script_text: str) -> list[str]:
    """Return list of defect codes: MISSING_SHEBANG, MISSING_STRICT_MODE, UNQUOTED_RM_VAR, LEGACY_BACKTICKS."""
    raise NotImplementedError("TODO: Implement static Bash script safety linter.")


def extract_iocs_regex(log_text: str) -> dict[str, list[str]]:
    """Extract sorted unique ipv4_addrs, cve_ids, and failed_users using anchored regex."""
    raise NotImplementedError("TODO: Implement regex IOC extractor.")


def evaluate_password_policy(password: str, min_len: int = 12) -> dict[str, object]:
    """Check length >= min_len, upper, lower, digit, symbol, and block common weak words."""
    raise NotImplementedError("TODO: Implement password policy evaluator.")


def classify_cia_impact(event_type: str) -> str:
    """Map security events (data_leak, checksum_tamper, ddos_outage) to Confidentiality, Integrity, or Availability."""
    raise NotImplementedError("TODO: Implement CIA triad event classifier.")
