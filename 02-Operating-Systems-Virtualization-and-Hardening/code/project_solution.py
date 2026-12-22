"""Unit 02 Capstone Solution — Hypervisor Allocation & Endpoint Audit."""


def audit_lab_fleet(host_ram_gb: int, host_cores: int, vms: list[dict], host_security: dict[str, bool]) -> dict[str, object]:
    usable = host_ram_gb - 4
    total_ram = sum(int(v.get("ram_gb", 0)) for v in vms)
    total_vcpus = sum(int(v.get("vcpus", 0)) for v in vms)
    vm_ok = total_ram <= usable and total_vcpus <= host_cores * 2
    controls = ("disk_encryption", "host_firewall", "auto_updates", "least_priv_user", "backup_321")
    missing = [c for c in controls if not host_security.get(c, False)]
    return {"ready": bool(vm_ok and not missing), "vm_ok": vm_ok, "missing_controls": missing}
