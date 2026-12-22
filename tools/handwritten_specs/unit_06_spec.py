"""Instructor Verification Spec for Unit 06 Handwritten Check."""


def verify(mod) -> list[str]:
    errs = []
    if "restorecon" not in getattr(mod, "P1_SELINUX_COMMAND", ""):
        errs.append("P1_SELINUX_COMMAND expected restorecon")
    if getattr(mod, "P2_JOURNAL_DIR", "") != "/var/log/journal":
        errs.append("P2_JOURNAL_DIR expected '/var/log/journal'")
    if getattr(mod, "P3_CRON_WEEKDAYS_2AM", "") != "15 2 * * 1-5":
        errs.append("P3_CRON_WEEKDAYS_2AM expected '15 2 * * 1-5'")
    try:
        if not (mod.is_safe_firewall_port("443/tcp") and not mod.is_safe_firewall_port("23/tcp")):
            errs.append("is_safe_firewall_port failed")
    except Exception as exc:
        errs.append(f"is_safe_firewall_port error: {exc}")
    return errs
