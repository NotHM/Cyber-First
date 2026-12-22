"""Unit 02 Student Lab — OS Roles, Hypervisor Allocation, Licensing & SQLite Asset Audit."""


def classify_os_role(os_name: str) -> str:
    """Classify an OS into workstation, server, mobile, embedded, or hypervisor."""
    raise NotImplementedError("TODO: Implement classify_os_role.")


def allocate_vm_resources(host_ram_gb: int, host_cores: int, guests: list[dict]) -> dict[str, object]:
    """Check whether requested guest VMs fit within host RAM (leaving >= 4GB for HostOS) and cores."""
    raise NotImplementedError("TODO: Implement hypervisor RAM/vCPU allocation check.")


def evaluate_license_compliance(license_name: str, commercial_closed_source: bool) -> dict[str, object]:
    """Evaluate MIT, Apache-2.0, GPL-3.0, and Proprietary license compatibility for closed distribution."""
    raise NotImplementedError("TODO: Implement license compliance evaluator.")


def query_unpatched_hosts(records: list[tuple[str, str, int]], min_patch_level: int) -> list[str]:
    """Use stdlib sqlite3 (:memory:) with parameterized SQL to return hostnames below min_patch_level."""
    raise NotImplementedError("TODO: Use sqlite3 parameterized query to return unpatched hostnames sorted.")


def score_endpoint_hardening(cfg: dict[str, bool]) -> dict[str, object]:
    """Score endpoint hardening controls (disk_encryption, host_firewall, auto_updates, least_priv_user, mfa_enabled)."""
    raise NotImplementedError("TODO: Implement endpoint hardening scorer.")
