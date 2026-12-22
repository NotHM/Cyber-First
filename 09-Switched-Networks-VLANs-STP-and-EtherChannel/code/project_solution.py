"""Unit 09 Capstone Solution — Enterprise Layer-2 Switching & STP Health Auditor."""


def audit_switched_campus(switches: list[dict], trunk_a: dict, trunk_b: dict) -> dict[str, object]:
    root = min(switches, key=lambda s: (int(s["priority"]), s["mac"].lower()))["name"]
    native_ok = trunk_a["native_vlan"] == trunk_b["native_vlan"] and trunk_a["native_vlan"] != 1
    vlans_ok = set(trunk_a["allowed_vlans"]) == set(trunk_b["allowed_vlans"])
    return {"root_bridge": root, "trunk_secure": bool(native_ok and vlans_ok)}
