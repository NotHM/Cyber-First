"""Unit 06 Student Lab — Cron Validation, SELinux Contexts, Firewalld & Journald."""


def validate_cron_expression(expr: str) -> bool:
    """Validate a 5-field crontab schedule (min, hour, dom, mon, dow) supporting *, */step, ranges."""
    raise NotImplementedError("TODO: Implement 5-field cron validator.")


def audit_selinux_and_firewall(selinux_mode: str, file_ctx: str, allowed_ports: list[str], target_port: str) -> dict[str, object]:
    """Verify Enforcing mode, httpd_sys_content_t context, and firewalld port allowlist."""
    raise NotImplementedError("TODO: Implement SELinux + firewalld access evaluator.")


def detect_ntp_and_auth_anomalies(journal_rows: list[dict]) -> dict[str, object]:
    """Detect non-monotonic NTP clock skew and >= 3 SSH auth failures per source IP."""
    raise NotImplementedError("TODO: Implement journald NTP skew + brute-force detector.")
