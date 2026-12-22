"""Unit 01 Capstone Project Solution — Workstation Specifier & Safety Gate."""

import math


def evaluate_build_spec(spec: dict) -> dict[str, object]:
    watts = spec.get("component_watts", [])
    psu_rated = spec.get("psu_rated_watts", 0)
    recommended_psu = int(math.ceil(sum(watts) * 1.25))
    psu_ok = psu_rated >= recommended_psu

    raid = str(spec.get("raid_level", "")).upper()
    drives = int(spec.get("drive_count", 0))
    drive_tb = float(spec.get("drive_tb", 0))
    if raid == "RAID1" and drives >= 2:
        usable_tb, ft = drive_tb, drives - 1
    elif raid == "RAID5" and drives >= 3:
        usable_tb, ft = (drives - 1) * drive_tb, 1
    elif raid == "RAID10" and drives >= 4 and drives % 2 == 0:
        usable_tb, ft = (drives / 2) * drive_tb, 1
    else:
        usable_tb, ft = 0.0, 0

    safety = spec.get("safety", {})
    safety_ok = all(bool(safety.get(k)) for k in ("esd_strap_grounded", "ac_unplugged_discharged", "psu_sealed", "epa_ewaste"))
    approved = bool(psu_ok and ft >= 1 and safety_ok)
    return {
        "approved": approved,
        "recommended_psu": recommended_psu,
        "psu_ok": psu_ok,
        "usable_tb": round(usable_tb, 2),
        "fault_tolerance": ft,
        "safety_ok": safety_ok,
    }
