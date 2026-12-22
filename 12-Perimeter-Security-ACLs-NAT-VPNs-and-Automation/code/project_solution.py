"""Unit 12 Capstone Solution — DMZ Edge Policy, ACL & IPsec Verifier."""

import ipaddress


def verify_edge_firewall(packets: list[dict], rules: list[dict], vpn_cfg: dict) -> dict[str, object]:
    results = []
    for pkt in packets:
        action = "DENY"
        for rule in rules:
            s_ok = rule["src"] == "ANY" or ipaddress.IPv4Address(pkt["src_ip"]) in ipaddress.IPv4Network(rule["src"], strict=False)
            p_ok = rule["dst_port"] == "ANY" or int(rule["dst_port"]) == int(pkt["dst_port"])
            if s_ok and p_ok:
                action = rule["action"].upper()
                break
        results.append(action)
    vpn_ok = vpn_cfg.get("ike_version") == 2 and vpn_cfg.get("protocol") == "ESP" and vpn_cfg.get("cipher") == "AES-256-GCM"
    return {"decisions": results, "vpn_secure": vpn_ok}
