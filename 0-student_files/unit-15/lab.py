"""Unit 15 Student Lab — Rules of Engagement, CVSS Triage & GTFOBins/SUID Audit."""


def authorize_pentest_target(target_ip: str, roe_cidrs: list[str], signed_roe: bool) -> bool:
    """Authorize scanning ONLY when signed_roe is True and target_ip falls inside roe_cidrs."""
    raise NotImplementedError("TODO: Implement Rules of Engagement target authorization gate.")


def prioritize_vulnerabilities(findings: list[dict]) -> list[dict]:
    """Classify CVSS score (Critical >=9.0, High >=7.0, Medium >=4.0, Low) and sort descending."""
    raise NotImplementedError("TODO: Implement CVSS severity classifier and sorter.")


def audit_suid_gtfobins(suid_paths: list[str]) -> list[str]:
    """Flag risky SUID binaries (python3, vim, bash, find, nmap, less) enabling privilege escalation."""
    raise NotImplementedError("TODO: Implement GTFOBins SUID privilege escalation auditor.")
