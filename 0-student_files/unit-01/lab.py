"""Unit 01 Student Lab — Computing Foundations, Hardware Sizing & Safety."""


def convert_notational_value(value_str: str, from_base: int) -> dict[str, str | int]:
    """Parse value_str in base 2, 10, or 16 and return decimal, binary, and hex forms."""
    raise NotImplementedError("TODO: Implement convert_notational_value for bases 2, 10, 16.")


def calculate_psu_wattage(component_watts: list[int], headroom: float = 1.25) -> int:
    """Return recommended PSU wattage rounded up to nearest integer after safety headroom."""
    raise NotImplementedError("TODO: Sum non-negative component_watts and apply headroom >= 1.0.")


def calculate_raid_capacity(raid_level: str, drive_count: int, drive_tb: float) -> dict[str, float | int]:
    """Compute usable TB and single-drive fault tolerance for RAID0, RAID1, RAID5, RAID6, RAID10."""
    raise NotImplementedError("TODO: Implement RAID usable capacity and fault tolerance rules.")


def select_filesystem(os_name: str, max_file_gb: float, cross_platform: bool) -> str:
    """Return best filesystem (exFAT, NTFS, APFS, ext4, XFS) from OS and file-size constraints."""
    raise NotImplementedError("TODO: Implement filesystem selection logic.")


def audit_hardware_safety(checks: dict[str, bool]) -> dict[str, object]:
    """Audit ESD strap, unplugged AC, sealed PSU intact, Li-ion EPA disposal, and R2 e-waste."""
    raise NotImplementedError("TODO: Implement mandatory hardware safety audit.")
