"""Unit 05 Reference Solution — Linux Accounts, OpenSSH Hardening & Process Triage."""


def audit_passwd_accounts(passwd_lines: list[str]) -> dict[str, list[str]]:
    uid_zero, interactive = [], []
    nologin = {"/sbin/nologin", "/usr/sbin/nologin", "/bin/false"}
    for line in passwd_lines:
        raw = line.strip()
        if not raw or raw.startswith("#"):
            continue
        cols = raw.split(":")
        if len(cols) != 7:
            continue
        user, uid, shell = cols[0], int(cols[2]), cols[6]
        if uid == 0:
            uid_zero.append(user)
        if shell not in nologin:
            interactive.append(user)
    return {"uid_zero_users": sorted(uid_zero), "interactive_shell_users": sorted(interactive)}


def audit_sshd_config(config_text: str) -> dict[str, object]:
    settings: dict[str, str] = {}
    for line in config_text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        parts = stripped.split(None, 1)
        if len(parts) == 2:
            settings[parts[0].lower()] = parts[1].strip().lower()
    issues = []
    if settings.get("permitrootlogin") != "no":
        issues.append("PERMIT_ROOT_LOGIN")
    if settings.get("passwordauthentication") != "no":
        issues.append("PASSWORD_AUTH_ENABLED")
    if settings.get("pubkeyauthentication") != "yes":
        issues.append("PUBKEY_DISABLED")
    try:
        tries = int(settings.get("maxauthtries", "6"))
    except ValueError:
        tries = 99
    if tries > 4:
        issues.append("MAX_AUTH_TRIES_HIGH")
    return {"hardened": len(issues) == 0, "issues": issues}


def parse_systemd_units(unit_lines: list[str]) -> dict[str, list[str]]:
    running, failed = [], []
    for line in unit_lines:
        cols = line.split()
        if len(cols) < 4:
            continue
        unit, active, sub = cols[0], cols[2], cols[3]
        if active == "active" and sub == "running":
            running.append(unit)
        elif active == "failed" or sub == "failed":
            failed.append(unit)
    return {"active_running": sorted(running), "failed_units": sorted(failed)}


def triage_high_cpu_processes(proc_rows: list[dict], threshold_pct: float = 80.0) -> list[dict]:
    flagged = [r for r in proc_rows if float(r.get("cpu_pct", 0.0)) >= threshold_pct]
    return sorted(flagged, key=lambda r: (-float(r["cpu_pct"]), int(r.get("pid", 0))))
