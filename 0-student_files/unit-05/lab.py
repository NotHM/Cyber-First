"""Unit 05 Student Lab — Linux Accounts, OpenSSH Hardening & Process Triage."""


def audit_passwd_accounts(passwd_lines: list[str]) -> dict[str, list[str]]:
    """Parse /etc/passwd lines and return uid_zero_users and interactive_shell_users."""
    raise NotImplementedError("TODO: Implement /etc/passwd line auditor.")


def audit_sshd_config(config_text: str) -> dict[str, object]:
    """Check PermitRootLogin no, PasswordAuthentication no, PubkeyAuthentication yes, MaxAuthTries <= 4."""
    raise NotImplementedError("TODO: Implement OpenSSH daemon hardening auditor.")


def parse_systemd_units(unit_lines: list[str]) -> dict[str, list[str]]:
    """Group systemd unit status rows into active_running and failed_units."""
    raise NotImplementedError("TODO: Implement systemd unit parser.")


def triage_high_cpu_processes(proc_rows: list[dict], threshold_pct: float = 80.0) -> list[dict]:
    """Filter processes >= threshold_pct sorted descending by cpu_pct."""
    raise NotImplementedError("TODO: Implement CPU process triage filter.")
