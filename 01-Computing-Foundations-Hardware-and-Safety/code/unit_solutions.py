"""Unit 01 Reference Solution — Computing Foundations, Hardware Sizing & Safety."""

import math


def convert_notational_value(value_str: str, from_base: int) -> dict[str, str | int]:
    if from_base not in (2, 10, 16):
        raise ValueError(f"Unsupported base: {from_base}")
    cleaned = value_str.strip()
    if not cleaned:
        raise ValueError("Empty value string")
    num = int(cleaned, from_base)
    if num < 0:
        raise ValueError("Negative values not supported in unsigned byte display")
    return {
        "decimal": num,
        "binary": f"0b{num:b}",
        "hex": f"0x{num:X}",
    }


def calculate_psu_wattage(component_watts: list[int], headroom: float = 1.25) -> int:
    if not component_watts:
        raise ValueError("component_watts must not be empty")
    if headroom < 1.0:
        raise ValueError("headroom must be >= 1.0")
    for w in component_watts:
        if w < 0:
            raise ValueError("Component wattage cannot be negative")
    return int(math.ceil(sum(component_watts) * headroom))


def calculate_raid_capacity(raid_level: str, drive_count: int, drive_tb: float) -> dict[str, float | int]:
    lvl = raid_level.strip().upper().replace(" ", "")
    if drive_tb <= 0:
        raise ValueError("drive_tb must be positive")
    if lvl == "RAID0":
        if drive_count < 2:
            raise ValueError("RAID0 requires >= 2 drives")
        return {"usable_tb": round(drive_count * drive_tb, 2), "fault_tolerance": 0}
    if lvl == "RAID1":
        if drive_count < 2:
            raise ValueError("RAID1 requires >= 2 drives")
        return {"usable_tb": round(drive_tb, 2), "fault_tolerance": drive_count - 1}
    if lvl == "RAID5":
        if drive_count < 3:
            raise ValueError("RAID5 requires >= 3 drives")
        return {"usable_tb": round((drive_count - 1) * drive_tb, 2), "fault_tolerance": 1}
    if lvl == "RAID6":
        if drive_count < 4:
            raise ValueError("RAID6 requires >= 4 drives")
        return {"usable_tb": round((drive_count - 2) * drive_tb, 2), "fault_tolerance": 2}
    if lvl == "RAID10":
        if drive_count < 4 or drive_count % 2 != 0:
            raise ValueError("RAID10 requires an even drive_count >= 4")
        return {"usable_tb": round((drive_count / 2) * drive_tb, 2), "fault_tolerance": 1}
    raise ValueError(f"Unsupported RAID level: {raid_level}")


def select_filesystem(os_name: str, max_file_gb: float, cross_platform: bool) -> str:
    if max_file_gb < 0:
        raise ValueError("max_file_gb cannot be negative")
    if cross_platform:
        return "exFAT"
    norm = os_name.strip().lower()
    if norm == "windows":
        return "NTFS"
    if norm == "macos":
        return "APFS"
    if norm == "linux":
        return "XFS" if max_file_gb >= 16000 else "ext4"
    raise ValueError(f"Unsupported OS: {os_name}")


def audit_hardware_safety(checks: dict[str, bool]) -> dict[str, object]:
    required = ("esd_strap_grounded", "ac_unplugged_discharged", "psu_sealed", "li_ion_epa_routed", "ewaste_r2_certified")
    violations = [k for k in required if not checks.get(k, False)]
    return {"passed": len(violations) == 0, "violations": violations}
