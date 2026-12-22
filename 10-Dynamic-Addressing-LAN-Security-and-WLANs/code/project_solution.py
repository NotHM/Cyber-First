"""Unit 10 Capstone Solution — Campus LAN & WLAN Defense Verifier."""


def audit_lan_wlan_posture(ports: list[dict], beacons: list[dict], expected_ssid: str, trusted_ouis: list[str]) -> dict[str, object]:
    bad_ports = [p["port"] for p in ports if p.get("role") == "access" and (not p.get("port_security") or not p.get("bpdu_guard"))]
    trusted = {o.upper() for o in trusted_ouis}
    rogue = [b["bssid"] for b in beacons if b.get("ssid") == expected_ssid and ":".join(b["bssid"].upper().split(":")[:3]) not in trusted]
    return {"secure": not bad_ports and not rogue, "bad_ports": bad_ports, "rogue_aps": rogue}
