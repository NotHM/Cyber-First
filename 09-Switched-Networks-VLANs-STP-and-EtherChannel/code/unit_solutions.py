"""Unit 09 Reference Solution — 802.1Q VLAN Trunks, STP Root Bridge & LACP EtherChannel."""


def audit_trunk_native_vlans(switch_a: dict, switch_b: dict) -> dict[str, object]:
    native_match = int(switch_a["native_vlan"]) == int(switch_b["native_vlan"])
    set_a = set(switch_a.get("allowed_vlans", []))
    set_b = set(switch_b.get("allowed_vlans", []))
    only_a = sorted(set_a - set_b)
    only_b = sorted(set_b - set_a)
    ok = native_match and not only_a and not only_b
    return {"healthy": ok, "native_match": native_match, "vlan_mismatch_a": only_a, "vlan_mismatch_b": only_b}


def elect_stp_root_bridge(switches: list[dict]) -> str:
    if not switches:
        raise ValueError("switches cannot be empty")
    best = min(
        switches,
        key=lambda s: (int(s["priority"]), s["mac"].replace(":", "").replace(".", "").lower()),
    )
    return str(best["name"])


def check_etherchannel_compatibility(port_a: dict, port_b: dict) -> dict[str, object]:
    reasons = []
    if port_a["speed_mbps"] != port_b["speed_mbps"]:
        reasons.append("SPEED_MISMATCH")
    if port_a["duplex"].lower() != port_b["duplex"].lower():
        reasons.append("DUPLEX_MISMATCH")
    if set(port_a.get("allowed_vlans", [])) != set(port_b.get("allowed_vlans", [])):
        reasons.append("VLAN_MISMATCH")
    ma, mb = port_a["lacp_mode"].lower(), port_b["lacp_mode"].lower()
    if ma == "passive" and mb == "passive":
        reasons.append("BOTH_PASSIVE_NO_NEGOTIATION")
    if "on" in (ma, mb) and ma != mb:
        reasons.append("STATIC_ON_LACP_CONFLICT")
    return {"bundle_up": len(reasons) == 0, "reasons": reasons}
