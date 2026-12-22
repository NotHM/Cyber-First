"""Unit 06 Reference Solution — Cron Validation, SELinux Contexts, Firewalld & Journald."""

from collections import Counter
import re


def _valid_cron_field(field: str, lo: int, hi: int) -> bool:
    for part in field.split(","):
        m = re.fullmatch(r"(\*|\d+(?:-\d+)?)(?:/(\d+))?", part)
        if not m:
            return False
        base, step = m.group(1), m.group(2)
        if step is not None and int(step) <= 0:
            return False
        if base != "*":
            if "-" in base:
                a, b = map(int, base.split("-"))
                if not (lo <= a <= b <= hi):
                    return False
            else:
                v = int(base)
                if not (lo <= v <= hi):
                    return False
    return True


def validate_cron_expression(expr: str) -> bool:
    fields = expr.strip().split()
    if len(fields) != 5:
        return False
    bounds = ((0, 59), (0, 23), (1, 31), (1, 12), (0, 7))
    return all(_valid_cron_field(f, lo, hi) for f, (lo, hi) in zip(fields, bounds))


def audit_selinux_and_firewall(selinux_mode: str, file_ctx: str, allowed_ports: list[str], target_port: str) -> dict[str, object]:
    enforcing = selinux_mode.strip().lower() == "enforcing"
    ctx_ok = file_ctx.strip() == "httpd_sys_content_t"
    fw_ok = target_port in allowed_ports
    return {
        "secure_posture": enforcing,
        "web_accessible": ctx_ok and fw_ok,
        "enforcing": enforcing,
        "ctx_ok": ctx_ok,
        "fw_ok": fw_ok,
    }


def detect_ntp_and_auth_anomalies(journal_rows: list[dict]) -> dict[str, object]:
    skew = False
    prev_ts = -1
    fails: Counter[str] = Counter()
    for row in journal_rows:
        ts = int(row["ts"])
        if ts < prev_ts:
            skew = True
        prev_ts = ts
        if row.get("event") == "AUTH_FAIL":
            fails[row["src_ip"]] += 1
    brute = sorted(ip for ip, cnt in fails.items() if cnt >= 3)
    return {"ntp_skew_detected": skew, "brute_force_ips": brute}
