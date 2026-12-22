"""Unit 06 Capstone Solution — RHCSA Security, Storage & Journald Remediation."""


def evaluate_rhcsa_remediation(state: dict) -> dict[str, object]:
    checks = {
        "selinux_enforcing": state.get("selinux_mode") == "Enforcing",
        "firewall_https_only": state.get("firewall_ports") == ["443/tcp"],
        "journal_persistent": state.get("journal_storage") == "persistent",
        "ntp_synced": bool(state.get("chrony_synced")),
        "rootless_container": bool(state.get("container_rootless")),
    }
    failed = [k for k, ok in checks.items() if not ok]
    return {"passed": not failed, "failed_checks": failed}
