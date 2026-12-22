"""Unit 04 Capstone Solution — Bash Security Linter & Incident Log Triager."""

import re


def run_script_and_log_audit(script_text: str, auth_log: str) -> dict[str, object]:
    defects = []
    if not script_text.startswith("#!/usr/bin/env bash"):
        defects.append("MISSING_SHEBANG")
    if "set -euo pipefail" not in script_text:
        defects.append("MISSING_STRICT_MODE")
    if re.search(r"rm\s+-rf\s+\$[A-Za-z_]", script_text):
        defects.append("UNQUOTED_RM_VAR")
    ips = sorted(set(re.findall(r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b", auth_log)))
    cves = sorted(set(re.findall(r"\bCVE-\d{4}-\d{4,7}\b", auth_log)))
    return {
        "script_safe": len(defects) == 0,
        "defects": defects,
        "ips": ips,
        "cves": cves,
    }
