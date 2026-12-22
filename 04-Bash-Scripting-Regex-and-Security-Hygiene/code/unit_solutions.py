"""Unit 04 Reference Solution — Strict Bash Linter, Regex IOC Extractor & Password Policy."""

import re


def lint_bash_script(script_text: str) -> list[str]:
    findings = []
    lines = script_text.splitlines()
    if not lines or not lines[0].startswith("#!/usr/bin/env bash"):
        findings.append("MISSING_SHEBANG")
    if "set -euo pipefail" not in script_text:
        findings.append("MISSING_STRICT_MODE")
    if re.search(r"rm\s+-rf\s+\$[A-Za-z_][A-Za-z0-9_]*", script_text):
        findings.append("UNQUOTED_RM_VAR")
    if "`" in script_text:
        findings.append("LEGACY_BACKTICKS")
    return findings


def extract_iocs_regex(log_text: str) -> dict[str, list[str]]:
    ips = sorted(set(re.findall(r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b", log_text)))
    cves = sorted(set(re.findall(r"\bCVE-\d{4}-\d{4,7}\b", log_text)))
    users = sorted(set(re.findall(r"Failed password for (?:invalid user )?([A-Za-z0-9_.-]+)", log_text)))
    return {"ipv4_addrs": ips, "cve_ids": cves, "failed_users": users}


def evaluate_password_policy(password: str, min_len: int = 12) -> dict[str, object]:
    banned = ("password", "qwerty", "123456", "admin123", "letmein")
    reasons = []
    if len(password) < min_len:
        reasons.append("TOO_SHORT")
    if not any(c.isupper() for c in password):
        reasons.append("NO_UPPER")
    if not any(c.islower() for c in password):
        reasons.append("NO_LOWER")
    if not any(c.isdigit() for c in password):
        reasons.append("NO_DIGIT")
    if not any(not c.isalnum() for c in password):
        reasons.append("NO_SYMBOL")
    lower = password.lower()
    if any(b in lower for b in banned):
        reasons.append("COMMON_PATTERN")
    return {"valid": len(reasons) == 0, "reasons": reasons}


def classify_cia_impact(event_type: str) -> str:
    table = {
        "data_leak": "Confidentiality",
        "plaintext_sniffing": "Confidentiality",
        "checksum_tamper": "Integrity",
        "config_alteration": "Integrity",
        "ddos_outage": "Availability",
        "ransomware_lockout": "Availability",
    }
    norm = event_type.strip().lower()
    if norm not in table:
        raise ValueError(f"Unknown event_type: {event_type}")
    return table[norm]
