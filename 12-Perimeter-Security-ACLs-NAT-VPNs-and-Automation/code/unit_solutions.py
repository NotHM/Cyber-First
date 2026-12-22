"""Unit 12 Reference Solution — Ordered ACLs, Shadow Detection, NAT/PAT & SDN REST Check."""

import ipaddress


def _ip_matches(ip_str: str, rule_net: str) -> bool:
    if rule_net.upper() == "ANY":
        return True
    return ipaddress.IPv4Address(ip_str) in ipaddress.IPv4Network(rule_net, strict=False)


def evaluate_acl(packet: dict, rules: list[dict]) -> dict[str, object]:
    for idx, rule in enumerate(rules):
        proto_ok = rule.get("proto", "ANY").upper() in ("ANY", packet["proto"].upper())
        src_ok = _ip_matches(packet["src_ip"], rule.get("src", "ANY"))
        dst_ok = _ip_matches(packet["dst_ip"], rule.get("dst", "ANY"))
        port_rule = rule.get("dst_port", "ANY")
        port_ok = str(port_rule).upper() == "ANY" or int(port_rule) == int(packet["dst_port"])
        if proto_ok and src_ok and dst_ok and port_ok:
            return {"action": rule["action"].upper(), "matched_rule_index": idx}
    return {"action": "DENY", "matched_rule_index": -1}


def detect_shadowed_acl_rules(rules: list[dict]) -> list[int]:
    shadowed = []
    for i in range(len(rules)):
        cur = rules[i]
        for j in range(i):
            prev = rules[j]
            if prev.get("src", "ANY").upper() == "ANY" and prev.get("dst", "ANY").upper() == "ANY" and str(prev.get("dst_port", "ANY")).upper() == "ANY" and prev.get("proto", "ANY").upper() == "ANY":
                shadowed.append(i)
                break
            if prev.get("src") == cur.get("src") and prev.get("dst") == cur.get("dst") and str(prev.get("dst_port")) == str(cur.get("dst_port")) and prev.get("proto") == cur.get("proto"):
                shadowed.append(i)
                break
    return shadowed


def translate_nat_pat(inside_local: str, inside_port: int, public_ip: str, table: dict) -> str:
    key = (inside_local, inside_port)
    if key not in table:
        next_port = 10000 + len(table)
        table[key] = f"{public_ip}:{next_port}"
    return table[key]
