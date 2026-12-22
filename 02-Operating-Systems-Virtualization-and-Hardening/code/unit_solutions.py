"""Unit 02 Reference Solution — OS Roles, Hypervisor Allocation, Licensing & SQLite Asset Audit."""

import sqlite3


def classify_os_role(os_name: str) -> str:
    norm = os_name.strip().lower()
    mapping = {
        "windows 11": "workstation",
        "macos": "workstation",
        "ubuntu desktop": "workstation",
        "rhel": "server",
        "ubuntu server": "server",
        "windows server": "server",
        "ios": "mobile",
        "android": "mobile",
        "esxi": "hypervisor",
        "proxmox": "hypervisor",
        "rtos": "embedded",
        "firmware": "embedded",
    }
    if norm not in mapping:
        raise ValueError(f"Unknown OS: {os_name}")
    return mapping[norm]


def allocate_vm_resources(host_ram_gb: int, host_cores: int, guests: list[dict]) -> dict[str, object]:
    if host_ram_gb < 8 or host_cores < 2:
        raise ValueError("Host requires at least 8GB RAM and 2 cores")
    usable_ram = host_ram_gb - 4
    req_ram = sum(int(g.get("ram_gb", 0)) for g in guests)
    req_cores = sum(int(g.get("vcpus", 0)) for g in guests)
    fits = req_ram <= usable_ram and req_cores <= host_cores * 2
    return {"fits": fits, "requested_ram_gb": req_ram, "usable_ram_gb": usable_ram, "requested_vcpus": req_cores}


def evaluate_license_compliance(license_name: str, commercial_closed_source: bool) -> dict[str, object]:
    lic = license_name.strip().upper()
    if lic in ("MIT", "APACHE-2.0"):
        return {"license": lic, "open_source": True, "allowed": True, "requires_source_disclosure": False}
    if lic == "GPL-3.0":
        return {"license": lic, "open_source": True, "allowed": not commercial_closed_source, "requires_source_disclosure": True}
    if lic == "PROPRIETARY":
        return {"license": lic, "open_source": False, "allowed": True, "requires_source_disclosure": False}
    raise ValueError(f"Unknown license: {license_name}")


def query_unpatched_hosts(records: list[tuple[str, str, int]], min_patch_level: int) -> list[str]:
    conn = sqlite3.connect(":memory:")
    try:
        cur = conn.cursor()
        cur.execute("CREATE TABLE hosts (hostname TEXT PRIMARY KEY, os TEXT NOT NULL, patch_level INTEGER NOT NULL)")
        cur.executemany("INSERT INTO hosts (hostname, os, patch_level) VALUES (?, ?, ?)", records)
        cur.execute("SELECT hostname FROM hosts WHERE patch_level < ? ORDER BY hostname ASC", (min_patch_level,))
        return [row[0] for row in cur.fetchall()]
    finally:
        conn.close()


def score_endpoint_hardening(cfg: dict[str, bool]) -> dict[str, object]:
    controls = ("disk_encryption", "host_firewall", "auto_updates", "least_priv_user", "mfa_enabled")
    missing = [c for c in controls if not cfg.get(c, False)]
    score = int(((len(controls) - len(missing)) / len(controls)) * 100)
    return {"score": score, "hardened": len(missing) == 0, "missing": missing}
